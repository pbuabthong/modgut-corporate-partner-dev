from django.db.models import Q
from functools import reduce
from operator import or_

"""Get query limitation from request"""
def get_limit(request):
    DEFAULT_LIMIT = -1
    try:
        limit = request.query_params.get('limit', DEFAULT_LIMIT)
        limit = int(limit)
    except ValueError:
        limit = DEFAULT_LIMIT
    return limit

"""Limit the size of serialized data by limitation from request"""
def get_query_limit(serialized_data, request):
    DEFAULT_LIMIT = -1
    try:
        limit = request.query_params.get('limit', DEFAULT_LIMIT)
        limit = int(limit)
    except ValueError:
        limit = DEFAULT_LIMIT
    if limit != -1:
        return serialized_data[:limit]
    return serialized_data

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
def filter_by_parts(serialized_data, request, fields):
    texts = request.query_params.getlist('texts[]', [])
    if not len(texts):
        return serialized_data
    for data in list(serialized_data):
        matches = []
        # Get the data from the fields and join them with '&' (Replace None with '' and convert to uppercase)
        field_data = '&'.join([str(data[field] if data[field] != None else '').upper() for field in fields])
        for text in texts:
            matches.append(text in field_data)
        if sum(matches) < len(texts):
            serialized_data.remove(data)
    return serialized_data

"""Filter the query set with the filter"""
def filter_by_parts_queryset(query_set, request, fields):
    texts = request.query_params.getlist('texts[]', [])
    if not len(texts):
        return query_set
    for field in fields:
        result = query_set.objects.filter(**{field: texts})
        # Assign the result to the query set if it is not empty
        if len(result):
            query_set = result
    return query_set

"""Filter single serialized query data with the filter"""
def filter_by_parts_single(serialized_data, request, fields):
    texts = request.query_params.getlist('texts[]', [])
    if not len(texts):
        return True
    matches = []
    # Get the data from the fields and join them with '&' (Replace None with '' and convert to uppercase)
    field_data = '&'.join([str(serialized_data[field] if serialized_data[field] != None else '').upper() for field in fields])
    for text in texts:
        matches.append(text in field_data)
    if sum(matches) < len(texts):
        return False
    return True
