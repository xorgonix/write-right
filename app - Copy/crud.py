from sqlalchemy.orm import Session
from .models import User, WritingSample
from .schemas import UserCreate, UserUpdate, WritingSampleCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def create_user(db: Session, user: UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = User(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, db_user: User, user_update: UserUpdate):
    if user_update.first_name:
        db_user.first_name = user_update.first_name
    if user_update.last_name:
        db_user.last_name = user_update.last_name
    if user_update.email:
        db_user.email = user_update.email
    if user_update.username:
        db_user.username = user_update.username
    if user_update.password:
        db_user.hashed_password = pwd_context.hash(user_update.password)
    if user_update.contact_number:
        db_user.contact_number = user_update.contact_number
    if user_update.address_line_1:
        db_user.address_line_1 = user_update.address_line_1
    if user_update.address_line_2:
        db_user.address_line_2 = user_update.address_line_2
    if user_update.city:
        db_user.city = user_update.city
    if user_update.state_prov:
        db_user.state_prov = user_update.state_prov
    if user_update.postal_code:
        db_user.postal_code = user_update.postal_code
    if user_update.country:
        db_user.country = user_update.country
    if user_update.language_preference:
        db_user.language_preference = user_update.language_preference
    if user_update.time_zone:
        db_user.time_zone = user_update.time_zone
    if user_update.email_notifications is not None:
        db_user.email_notifications = user_update.email_notifications
    if user_update.sms_notifications is not None:
        db_user.sms_notifications = user_update.sms_notifications
    db.commit()
    db.refresh(db_user)
    return db_user

def create_writing_sample(db: Session, writing_sample: WritingSampleCreate, user_id: int):
    db_sample = WritingSample(**writing_sample.dict(), owner_id=user_id)
    db.add(db_sample)
    db.commit()
    db.refresh(db_sample)
    return db_sample

def get_writing_samples_by_user_id(db: Session, user_id: int):
    return db.query(WritingSample).filter(WritingSample.owner_id == user_id).all()
