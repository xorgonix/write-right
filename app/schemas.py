# app/schemas.py
from pydantic import BaseModel, EmailStr
from fastapi import Form
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    email: EmailStr
    username: Optional[str]

class UserCreate(UserBase):
    password: str

    @classmethod
    def as_form(
        cls,
        first_name: Optional[str] = Form(None),
        last_name: Optional[str] = Form(None),
        email: str = Form(...),
        username: str = Form(...),
        password: str = Form(...)
    ):
        return cls(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username,
            password=password
        )

class UserUpdate(UserBase):
    password: Optional[str]
    contact_number: Optional[str]
    address_line_1: Optional[str]
    address_line_2: Optional[str]
    city: Optional[str]
    state_prov: Optional[str]
    postal_code: Optional[str]
    country: Optional[str]
    language_preference: Optional[str]
    time_zone: Optional[str]
    email_notifications: Optional[bool]
    sms_notifications: Optional[bool]

    @classmethod
    def as_form(
        cls,
        first_name: Optional[str] = Form(None),
        last_name: Optional[str] = Form(None),
        email: str = Form(None),
        username: str = Form(None),
        password: Optional[str] = Form(None),
        contact_number: Optional[str] = Form(None),
        address_line_1: Optional[str] = Form(None),
        address_line_2: Optional[str] = Form(None),
        city: Optional[str] = Form(None),
        state_prov: Optional[str] = Form(None),
        postal_code: Optional[str] = Form(None),
        country: Optional[str] = Form(None),
        language_preference: Optional[str] = Form(None),
        time_zone: Optional[str] = Form(None),
        email_notifications: Optional[bool] = Form(None),
        sms_notifications: Optional[bool] = Form(None)
    ):
        return cls(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username,
            password=password,
            contact_number=contact_number,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            city=city,
            state_prov=state_prov,
            postal_code=postal_code,
            country=country,
            language_preference=language_preference,
            time_zone=time_zone,
            email_notifications=email_notifications,
            sms_notifications=sms_notifications
        )

class User(UserBase):
    id: int
    created_at: datetime
    last_login: datetime
    is_active: bool

    class Config:
        from_attributes = True

class WritingSampleBase(BaseModel):
    title: str
    purpose: str
    long_content: str
    short_content: str
    style_guide: str
    directions: str

class WritingSampleCreate(WritingSampleBase):
    @classmethod
    def as_form(
        cls,
        title: str = Form(...),
        purpose: str = Form(...),
        long_content: str = Form(...),
        short_content: str = Form(...),
        style_guide: str = Form(...),
        directions: str = Form(...)
    ):
        return cls(
            title=title,
            purpose=purpose,
            long_content=long_content,
            short_content=short_content,
            style_guide=style_guide,
            directions=directions
        )

class WritingSample(WritingSampleBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True
