"""
Thin wrapper around Africa's Talking's SMS API. If AT_API_KEY isn't set
(e.g. local dev), messages are just logged to stdout instead of sent.
so the rest of the app works without needing real credentials.
"""
import logging

import httpx

from app.core.config import settings

logger = logging.getLogger("sms")

AT_SMS_URL = {
    "sandbox": "https://api.sandbox.africastalking.com/version1/messaging",
    "production": "https://api.africastalking.com/version1/messaging",
}


class SMSService:
    def __init__(self):
        self.configured = bool(settings.AT_API_KEY)
        env = "sandbox" if settings.AT_USERNAME == "sandbox" else "production"
        self.url = AT_SMS_URL[env]

    async def send_sms(self, phone_number: str, message: str) -> bool:
        if not self.configured:
            logger.info("[SMS:MOCK] to=%s message=%s", phone_number, message)
            return True

        headers = {
            "apiKey": settings.AT_API_KEY,
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
        }
        data = {
            "username": settings.AT_USERNAME,
            "to": phone_number,
            "message": message,
        }
        if settings.AT_SENDER_ID:
            data["from"] = settings.AT_SENDER_ID

        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.post(self.url, headers=headers, data=data)
            resp.raise_for_status()
            return True


sms_service = SMSService()
