# VOBIZ LiveKit Inbound Telephony Agent

A Python workspace for integrating LiveKit with inbound SIP telephony from VOBIZ.

## What this project includes

- FastAPI server for LiveKit room/token creation
- LiveKit JWT token generation and SIP gateway helper
- VOBIZ SIP provider integration scaffold
- Example inbound webhook endpoint for SIP events

## Setup

1. Copy `.env.example` to `.env`
2. Set your `LIVEKIT_*` and `SIP_PROVIDER_*` values
3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Run the app:

```bash
uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

## Recommended environment variables

- `LIVEKIT_API_URL`
- `LIVEKIT_API_KEY`
- `LIVEKIT_API_SECRET`
- `LIVEKIT_SIP_GATEWAY_NAME`
- `SIP_PROVIDER_API_URL`
- `SIP_PROVIDER_API_USER`
- `SIP_PROVIDER_API_PASSWORD`
- `SIP_PROVIDER_DID`
- `SIP_PROVIDER_INBOUND_WEBHOOK_SECRET`

## Notes

This project is a starting point. Use the `src/livekit_client.py` and `src/vobiz_sip.py` helpers to extend your SIP call handling.
