# app/models.py
from sqlalchemy import Column, Integer, String, Float, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    profile_picture = Column(String, nullable=True)
    contact_number = Column(String, nullable=True)
    address_line_1 = Column(String, nullable=True)
    address_line_2 = Column(String, nullable=True)
    city = Column(String, nullable=True)
    state_prov = Column(String, nullable=True)
    postal_code = Column(String, nullable=True)
    country = Column(String, nullable=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, default=datetime.utcnow)
    subscription_plan = Column(String, default="Free")
    subscription_status = Column(String, default="Active")
    renewal_date = Column(DateTime, default=datetime.utcnow)
    billing_information = Column(Text, nullable=True)
    language_preference = Column(String, default="English")
    time_zone = Column(String, default="UTC")
    email_notifications = Column(Boolean, default=True)
    sms_notifications = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)

    writing_samples = relationship("WritingSample", back_populates="owner")
    style_docs = relationship("StyleDoc", back_populates="user")  # Add this line

class WritingSample(Base):
    __tablename__ = "writing_samples"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    purpose = Column(Text)
    long_content = Column(Text)
    short_content = Column(Text)
    style_guide = Column(Text)
    directions = Column(Text)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="writing_samples")

class StyleDoc(Base):
    __tablename__ = "style_docs"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, index=True)
    document = Column(Text)
    tone_vocabulary = Column(Text)
    sentence_structure = Column(Text)
    formatting_themes = Column(Text)
    words_and_phrases = Column(Text)
    style_guide = Column(Text)
    
    # New columns for token and time usage
    tone_vocabulary_tokens_input = Column(Integer)
    tone_vocabulary_tokens_output = Column(Integer)
    tone_vocabulary_tokens_total = Column(Integer)
    tone_vocabulary_time_taken = Column(Float)

    sentence_structure_tokens_input = Column(Integer)
    sentence_structure_tokens_output = Column(Integer)
    sentence_structure_tokens_total = Column(Integer)
    sentence_structure_time_taken = Column(Float)

    formatting_themes_tokens_input = Column(Integer)
    formatting_themes_tokens_output = Column(Integer)
    formatting_themes_tokens_total = Column(Integer)
    formatting_themes_time_taken = Column(Float)

    words_and_phrases_tokens_input = Column(Integer)
    words_and_phrases_tokens_output = Column(Integer)
    words_and_phrases_tokens_total = Column(Integer)
    words_and_phrases_time_taken = Column(Float)

    style_guide_tokens_input = Column(Integer)
    style_guide_tokens_output = Column(Integer)
    style_guide_tokens_total = Column(Integer)
    style_guide_time_taken = Column(Float)

    user = relationship("User", back_populates="style_docs")
# In your User model, you should have:
# style_docs = relationship("StyleDoc", back_populates="user")