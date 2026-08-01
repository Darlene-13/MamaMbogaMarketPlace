import random
import string
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.otp import OTP
from app.services.sms import sms_service


def _generate_code(length: int) -> str:
    return "".join(random.choices(string.digits, k=length))


async def issue_otp(db: AsyncSession, phone_number: str) -> OTP:
    code = _generate_code(settings.OTP_LENGTH)
    otp = OTP(
        phone_number=phone_number,
        code=code,
        expires_at=datetime.utcnow() + timedelta(minutes=settings.OTP_EXPIRY_MINUTES),
    )
    db.add(otp)
    await db.commit()
    await db.refresh(otp)

    await sms_service.send_sms(
        phone_number,
        f"Your Mama Mboga verification code is {code}. It expires in "
        f"{settings.OTP_EXPIRY_MINUTES} minutes.",
    )
    return otp


async def verify_otp(db: AsyncSession, phone_number: str, code: str) -> bool:
    result = await db.execute(
        select(OTP)
        .where(OTP.phone_number == phone_number, OTP.code == code, OTP.is_used == False)  # noqa: E712
        .order_by(OTP.created_at.desc())
    )
    otp = result.scalars().first()
    if not otp:
        return False
    if otp.expires_at < datetime.utcnow():
        return False

    otp.is_used = True
    await db.commit()
    return True
