from django.db.models import Q
from functools import reduce
from operator import or_

"""Get query limitation from request"""
def get_query_limit(query_set, request):
    DEFAULT_LIMIT = -1
    try:
        limit = request.query_params.get('limit', DEFAULT_LIMIT)
        limit = int(limit)
    except ValueError:
        limit = DEFAULT_LIMIT
    return query_set if limit == -1 else query_set[:limit]

"""Create a query part for texts search and filter the query set with it"""
def get_query_from_parts(query_set, texts, fields):
    parts = []
    for text in texts:
        for field in fields:
            parts.append(Q(**{field: text}))
    if not len(parts):
        return query_set
    query = reduce(or_, parts)
    query_set = query_set.filter(query).distinct()
    return query_set

"""Filter the serialized query set with the filter"""
def filter_by_parts(serialized_query_set, request, fields):
    texts = request.query_params.getlist('texts[]', [])
    if not len(texts):
        return serialized_query_set
    for data in list(serialized_query_set):
        matches = []
        field_data = '&'.join([str(data[field] or '') for field in fields])
        for text in texts:
            matches.append(text in field_data)
        if sum(matches) < len(texts):
            serialized_query_set.remove(data)
    return serialized_query_set

            