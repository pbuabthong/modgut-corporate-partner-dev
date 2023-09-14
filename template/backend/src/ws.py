from redis import asyncio as aioredis
import asyncio
import json 

import os
import environ

import django
import websockets

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'corp_backend.settings')
environ.Env.read_env()
django.setup()

from django.contrib.contenttypes.models import ContentType
from sesame.utils import get_user

async def handler(websocket):
    sesame = await websocket.recv()
    user = await asyncio.to_thread(get_user, sesame)
    if user is None:
        await websocket.close(1011, 'Authentication Failed')
        return

    await websocket.wait_closed()

async def process_consent_responsed():
    """
    Handle incoming consent response messages from Redis.
    """
    redis = aioredis.from_url('redis://localhost:6379/1')
    pubsub = redis.pubsub()
    await pubsub.subscribe('notify_consent_responsed')
    async for message in pubsub.listen():
        if message['type'] != 'message':
            continue
        data = json.loads(message['data'])
        # TODO: notify to nurse


async def main():
    print('Starting WebSocket server...')
    async with websockets.serve(handler, 'localhost', 8100):
        await process_consent_responsed()  # run forever

if __name__ == "__main__":
    asyncio.run(main())