import os
import hmac
import hashlib
import json
import requests
from typing import Any

class VobizSipProvider:
    def __init__(self):
        self.api_url = os.getenv("SIP_PROVIDER_API_URL")
        self.username = os.getenv("SIP_PROVIDER_API_USER")
        self.password = os.getenv("SIP_PROVIDER_API_PASSWORD")
        self.did = os.getenv("SIP_PROVIDER_DID")
        self.webhook_secret = os.getenv("SIP_PROVIDER_INBOUND_WEBHOOK_SECRET")
        if not (self.api_url and self.username and self.password and self.did):
            raise ValueError("SIP_PROVIDER_API_URL, SIP_PROVIDER_API_USER, SIP_PROVIDER_API_PASSWORD, and SIP_PROVIDER_DID are required")

    def dial_to_sip_trunk(self, phone_number: str, room_name: str, caller_id: str | None = None) -> dict[str, Any]:
        payload = {
            "from": self.did,
            "to": phone_number,
            "room": room_name,
            "caller_id": caller_id or self.did,
        }
        url = f"{self.api_url.rstrip('/')}/sip/calls"
        response = requests.post(url, json=payload, auth=(self.username, self.password), timeout=15)
        response.raise_for_status()
        return response.json()

    def verify_webhook(self, payload: dict[str, Any], signature: str | None) -> bool:
        if not self.webhook_secret or not signature:
            return False
        body = json.dumps(payload, separators=(",", ":"), sort_keys=True)
        digest = hmac.new(self.webhook_secret.encode(), body.encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(digest, signature)
