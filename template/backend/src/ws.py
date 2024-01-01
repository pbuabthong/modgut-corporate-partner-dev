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
WS_HOST = env('WS_HOST')
WS_PORT = env('WS_PORT')
REDIS_URL = env('REDIS_URL')

NURSE_WSS = {}

async def validate_token(websocket, token):
    user = await asyncio.to_thread(get_user, token)
    if user is None:
        print(f'Invalid token {token} (REJECTED)')
        await websocket.close(1011, 'Authentication Failed: Expired token')
        return False
    return True

async def handler(websocket):
    # Check if the token is valid
    token = await websocket.recv()
    is_valid = await validate_token(websocket, token)
    if not is_valid:
        return
    # Add the websocket to the list of connected nurses
    NURSE_WSS[token] = websocket
    print(f'New connection from nurse with token {token}')
    # Wait for the websocket to be closed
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
        # Check if the token is in the list of connected nurses
        token = data['token']
        if token not in NURSE_WSS.keys():
            print(f'Nurse with token {token} is not connected (REJECTED)')
            continue
        # Check if the token is valid
        nurse_ws = NURSE_WSS[token]
        is_valid = await validate_token(nurse_ws, token)
        if not is_valid:
            continue
        # Send the token to the nurse and remove it from the list
        await nurse_ws.send(json.dumps(data))
        await nurse_ws.close()
        print(f'Consent responsed to nurse with token {token}')

async def main():
    print(f'Starting Websocket Server at {WS_HOST}:{WS_PORT}')
    async with websockets.serve(handler, WS_HOST, WS_PORT):
        await process_consent_responsed()  # run forever

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())