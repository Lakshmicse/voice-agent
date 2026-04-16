import os
from livekit import AccessToken, RoomGrant

class LiveKitClient:
    def __init__(self):
        self.api_url = os.getenv("LIVEKIT_API_URL")
        self.api_key = os.getenv("LIVEKIT_API_KEY")
        self.api_secret = os.getenv("LIVEKIT_API_SECRET")
        if not (self.api_url and self.api_key and self.api_secret):
            raise ValueError("LIVEKIT_API_URL, LIVEKIT_API_KEY, and LIVEKIT_API_SECRET are required")

    def create_access_token(self, room_name: str, identity: str, metadata: str | None = None) -> str:
        grant = RoomGrant(room=room_name)
        token = AccessToken(self.api_key, self.api_secret, identity=identity)
        token.add_grant(grant)
        if metadata:
            token.metadata = metadata
        return token.to_jwt()
