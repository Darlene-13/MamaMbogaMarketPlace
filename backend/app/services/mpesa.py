"""
Minimal M-Pesa Daraja STK Push integration. Without real MPESA_* credentials
configured, stk_push() returns a mocked "pending" response so orders can be
built and tested end-to-end before Daraja app approval comes through.

Flow: buyer confirms order -> stk_push() prompts their phone for M-Pesa PIN
-> Safaricom calls MPESA_CALLBACK_URL with the result -> update Payment row.
"""
import base64
import logging
from datetime import datetime

import httpx

from app.core.config import settings

logger = logging.getLogger("mpesa")

DARAJA_BASE = {
    "sandbox": "https://sandbox.safaricom.co.ke",
    "production": "https://api.safaricom.co.ke",
}


class MpesaService:
    def __init__(self):
        self.configured = bool(settings.MPESA_CONSUMER_KEY and settings.MPESA_CONSUMER_SECRET)
        self.base_url = DARAJA_BASE[settings.MPESA_ENV]

    async def _get_access_token(self) -> str:
        auth = base64.b64encode(
            f"{settings.MPESA_CONSUMER_KEY}:{settings.MPESA_CONSUMER_SECRET}".encode()
        ).decode()
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(
                f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials",
                headers={"Authorization": f"Basic {auth}"},
            )
            resp.raise_for_status()
            return resp.json()["access_token"]

    async def stk_push(self, phone_number: str, amount: float, account_reference: str, description: str) -> dict:
        if not self.configured:
            logger.info(
                "[MPESA:MOCK] STK push phone=%s amount=%s ref=%s", phone_number, amount, account_reference
            )
            return {
                "CheckoutRequestID": f"mock-{account_reference}",
                "ResponseDescription": "Success. Request accepted for processing (mocked - no MPESA_* creds set)",
            }

        token = await self._get_access_token()
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        password = base64.b64encode(
            f"{settings.MPESA_SHORTCODE}{settings.MPESA_PASSKEY}{timestamp}".encode()
        ).decode()

        payload = {
            "BusinessShortCode": settings.MPESA_SHORTCODE,
            "Password": password,
            "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline",
            "Amount": int(amount),
            "PartyA": phone_number.replace("+", ""),
            "PartyB": settings.MPESA_SHORTCODE,
            "PhoneNumber": phone_number.replace("+", ""),
            "CallBackURL": settings.MPESA_CALLBACK_URL,
            "AccountReference": account_reference,
            "TransactionDesc": description,
        }
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.post(
                f"{self.base_url}/mpesa/stkpush/v1/processrequest",
                headers={"Authorization": f"Bearer {token}"},
                json=payload,
            )
            resp.raise_for_status()
            return resp.json()


mpesa_service = MpesaService()
