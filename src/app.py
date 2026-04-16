import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from pydantic import BaseModel

from livekit_client import LiveKitClient
from vobiz_sip import VobizSipProvider

load_dotenv()

app = FastAPI(title="VOBIZ LiveKit Telephony Agent")

livekit = LiveKitClient()
vobiz = VobizSipProvider()

class RoomRequest(BaseModel):
    room_name: str
    identity: str
    metadata: str | None = None

class SipDialRequest(BaseModel):
    phone_number: str
    room_name: str
    caller_id: str | None = None

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/rooms")
async def create_room(request: RoomRequest):
    try:
        token = livekit.create_access_token(request.room_name, request.identity, metadata=request.metadata)
        return {
            "room_name": request.room_name,
            "identity": request.identity,
            "token": token,
            "livekit_api_url": os.getenv("LIVEKIT_API_URL"),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/sip/dial")
async def sip_dial(request: SipDialRequest):
    try:
        sip_response = vobiz.dial_to_sip_trunk(
            phone_number=request.phone_number,
            room_name=request.room_name,
            caller_id=request.caller_id,
        )
        return sip_response
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/sip/inbound")
async def sip_inbound_webhook(request: Request):
    payload = await request.json()
    signature = request.headers.get("X-VOBIZ-SIGNATURE")
    if not vobiz.verify_webhook(payload, signature):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")
    return JSONResponse(content={"received": True, "event": payload})
