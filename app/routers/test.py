# app/routers/test.py
from fastapi import APIRouter, Depends, HTTPException, status, Form, Request
from sqlalchemy.orm import Session
from app import schemas, crud, models
from app.database import SessionLocal
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/test", response_class=HTMLResponse)
async def get_test_style_guide(request: Request):
    return templates.TemplateResponse("test_style_guide.html", {"request": request})

@router.post("/test")
async def test_style_guide(
    request: Request,
    text: str = Form(...),
    db: Session = Depends(get_db)
):
    user_id = request.cookies.get("user_id")  # Assume user_id is stored in cookies
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Implement your logic to apply the style guide to the provided text
    rewritten_text = "Rewritten text based on style guide"
    return templates.TemplateResponse("test_result.html", {"request": request, "rewritten_text": rewritten_text})
