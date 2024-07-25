# app/main.py
from fastapi import FastAPI, Form, Request
from app.routers import auth, writing, style, test
from app.database import engine, Base
from fastapi.staticfiles import StaticFiles
from app.database import database
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware  # Correct import
from starlette.middleware import Middleware
from app.middleware import AuthMiddleware  # Import the AuthMiddleware

# Initialize the database
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app with middleware
app = FastAPI(
    middleware=[
        Middleware(SessionMiddleware, secret_key="your_secret_key"),
        Middleware(AuthMiddleware)  # Add the AuthMiddleware
    ]
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(writing.router, prefix="/writing", tags=["writing"])
app.include_router(style.router, prefix="/style", tags=["style"])
app.include_router(test.router, prefix="/test", tags=["test"])

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Initialize Jinja2 templates
templates = Jinja2Templates(directory="app/templates")

# Startup and shutdown events
@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

# Route handlers
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("landing.html", {"request": request, "user": request.state.user})

@app.get("/about", response_class=HTMLResponse)
async def get_about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request, "user": request.state.user})

@app.get("/contact", response_class=HTMLResponse)
async def get_contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request, "user": request.state.user})

@app.post("/contact", response_class=HTMLResponse)
async def post_contact(request: Request, name: str = Form(...), email: str = Form(...), message: str = Form(...)):
    return templates.TemplateResponse("contact.html", {"request": request, "message": "Thank you for your message!", "user": request.state.user})

@app.get("/dashboard", response_class=HTMLResponse)
async def get_dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request, "user": request.state.user})
