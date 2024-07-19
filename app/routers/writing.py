# app/routers/writing.py
from fastapi import APIRouter, Depends, HTTPException, status, Form, Request
from sqlalchemy.orm import Session
from app import schemas, crud, models
from app.database import SessionLocal
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/upload", response_class=HTMLResponse)
async def get_upload(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request, "user": request.state.user})

@router.post("/upload")
async def upload_writing_sample(
    request: Request,
    title: str = Form(...),
    purpose: str = Form(...),
    long_content: str = Form(...),
    short_content: str = Form(...),
    style_guide: str = Form(...),
    directions: str = Form(...),
    db: Session = Depends(get_db)
):
    user_id = request.cookies.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    writing_sample = schemas.WritingSampleCreate(
        title=title,
        purpose=purpose,
        long_content=long_content,
        short_content=short_content,
        style_guide=style_guide,
        directions=directions
    )
    crud.create_writing_sample(db=db, writing_sample=writing_sample, user_id=user_id)
    return RedirectResponse(url="/writing/success", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/success", response_class=HTMLResponse)
async def get_success(request: Request):
    return templates.TemplateResponse("upload_success.html", {"request": request, "user": request.state.user})
