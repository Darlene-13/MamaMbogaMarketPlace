from pydantic import BaseModel, Field, field_validator

from app.models.user import UserRole


def _normalize_kenyan_phone(v: str) -> str:
    v = v.strip().replace(" ", "").replace("-", "")
    if v.startswith("0") and len(v) == 10:
        v = "+254" + v[1:]
    elif v.startswith("254"):
        v = "+" + v
    elif not v.startswith("+254"):
        raise ValueError("Phone number must be a valid Kenyan number, e.g. 0712345678 or +254712345678")
    if len(v) != 13:
        raise ValueError("Phone number must be a valid Kenyan number, e.g. 0712345678 or +254712345678")
    return v


class RegisterRequest(BaseModel):
    phone_number: str
    full_name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=6)
    role: UserRole = UserRole.BUYER

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        return _normalize_kenyan_phone(v)


class VerifyOTPRequest(BaseModel):
    phone_number: str
    code: str

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        return _normalize_kenyan_phone(v)


class ResendOTPRequest(BaseModel):
    phone_number: str

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        return _normalize_kenyan_phone(v)


class LoginRequest(BaseModel):
    phone_number: str
    password: str

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        return _normalize_kenyan_phone(v)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
