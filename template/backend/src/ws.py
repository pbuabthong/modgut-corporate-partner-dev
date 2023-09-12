import asyncio

import os
import environ
import django

import websockets

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'corp_backend.settings')
environ.Env.read_env()
django.setup()


from sesame.utils import get_user

async def handler(websocket):
    sesame = await websocket.recv()
    user = await asyncio.to_thread(get_user, sesame)
    if user is None:
        await websocket.close(1011, "authentication failed")
        return

    await websocket.send(f"Hello {user}!")


async def main():
    print("Starting WebSocket server...")
    async with websockets.serve(handler, "localhost", 8100):
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    asyncio.run(main())