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

from sesame.utils import get_user

env = environ.Env(DEBUG=(bool, False))
WS_PORT = env('WS_PORT')
REDIS_URL = env('REDIS_URL')

NURSE_WSS = {}

async def handler(websocket):
    token = await websocket.recv()
    print(f'New connection from nurse with token {token}')
    # user = await asyncio.to_thread(get_user, sesame)
    # if user is None:
    #     await websocket.close(1011, 'Authentication Failed')
    #     return
    NURSE_WSS[token] = websocket
    try:
        await websocket.wait_closed()
    finally:
        NURSE_WSS.pop(token)
        print(f'Nurse with token {token} disconnected')

async def process_consent_responsed():
    """
    Handle incoming consent response messages from Redis.
    """
    redis = aioredis.from_url(REDIS_URL)
    pubsub = redis.pubsub()
    await pubsub.subscribe('notify_consent_responsed')
    async for message in pubsub.listen():
        if message['type'] != 'message':
            continue
        data = json.loads(message['data'])
        print(f'Incoming Data: {data}')

        # Check if the token is in the list of connected nurses
        token = data['token']
        if token not in NURSE_WSS.keys():
            print(f'Nurse with token {token} is not connected (REJECTED)')
            continue
        # Send the token to the nurse and remove it from the list
        nurse_ws = NURSE_WSS[token]
        await nurse_ws.send(json.dumps(data))
        await nurse_ws.close()
        print(f'Consent responsed to nurse with token {token}')

async def main():
    print(f'Starting Websocket Server at port {WS_PORT}')
    async with websockets.serve(handler, 'localhost', WS_PORT):
        await process_consent_responsed()  # run forever

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())