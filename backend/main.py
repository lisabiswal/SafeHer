
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from websocket_manager import manager

app = FastAPI(title="SAFEHER API")

@app.get("/")
def home():
    return {"message": "SAFEHER Backend Running"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(data)

    except WebSocketDisconnect:
        manager.disconnect(websocket)
