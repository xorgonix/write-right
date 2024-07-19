# app/middleware.py
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from app.crud import get_user_by_id
from sqlalchemy.orm import Session
from app.database import SessionLocal

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        session: Session = SessionLocal()
        try:
            user_id = request.cookies.get("user_id")
            if user_id:
                user = get_user_by_id(session, user_id)
                if user:
                    request.state.user = user
                else:
                    request.state.user = None
            else:
                request.state.user = None
            response = await call_next(request)
        finally:
            session.close()
        return response
