# app/routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status, Form, Request
from sqlalchemy.orm import Session
from app import schemas, crud, models
from app.database import SessionLocal
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from passlib.context import CryptContext

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def authenticate_user(db, email: str, password: str):
    user = crud.get_user_by_email(db, email=email)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

@router.get("/register", response_class=HTMLResponse)
async def get_register(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.post("/register")
async def register_user(
    first_name: str = Form(...),
    last_name: str = Form(...),
    email: str = Form(...),
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = schemas.UserCreate(
        first_name=first_name,
        last_name=last_name,
        email=email,
        username=username,
        password=password
    )
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = crud.create_user(db=db, user=user)
    return RedirectResponse(url="/auth/complete_profile", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/login", response_class=HTMLResponse)
async def get_login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login")
async def login_user(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = authenticate_user(db, email, password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    response = RedirectResponse(url="/auth/profile", status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(key="user_id", value=str(user.id))  # Set a cookie for user_id
    return response

@router.get("/profile", response_class=HTMLResponse)
async def get_profile(request: Request, db: Session = Depends(get_db)):
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return templates.TemplateResponse("profile.html", {"request": request, "user": user})

@router.post("/profile")
async def update_profile(
    request: Request,
    first_name: str = Form(None),
    last_name: str = Form(None),
    email: str = Form(None),
    username: str = Form(None),
    password: str = Form(None),
    contact_number: str = Form(None),
    address_line_1: str = Form(None),
    address_line_2: str = Form(None),
    city: str = Form(None),
    state_prov: str = Form(None),
    postal_code: str = Form(None),
    country: str = Form(None),
    language_preference: str = Form(None),
    time_zone: str = Form(None),
    email_notifications: bool = Form(None),
    sms_notifications: bool = Form(None),
    db: Session = Depends(get_db)
):
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user_update = schemas.UserUpdate(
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
    updated_user = crud.update_user(db=db, db_user=user, user_update=user_update)
    return RedirectResponse(url="/auth/profile", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/complete_profile", response_class=HTMLResponse)
async def get_complete_profile(request: Request):
    return templates.TemplateResponse("complete_profile.html", {"request": request})

@router.post("/complete_profile")
async def complete_profile(
    request: Request,
    contact_number: str = Form(None),
    address_line_1: str = Form(None),
    address_line_2: str = Form(None),
    city: str = Form(None),
    state_prov: str = Form(None),
    postal_code: str = Form(None),
    country: str = Form(None),
    language_preference: str = Form("English"),
    time_zone: str = Form("UTC"),
    email_notifications: bool = Form(True),
    sms_notifications: bool = Form(False),
    db: Session = Depends(get_db)
):
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user_update = schemas.UserUpdate(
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
    updated_user = crud.update_user(db=db, db_user=user, user_update=user_update)
    return RedirectResponse(url="/auth/profile", status_code=status.HTTP_303_SEE_OTHER)
