from fastapi import APIRouter

from app.api.routes import admin, auth, courses, documents, generation, system


api_router = APIRouter()
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(admin.router, tags=["admin"])
api_router.include_router(system.router, tags=["system"])
api_router.include_router(courses.router, tags=["courses"])
api_router.include_router(documents.router, tags=["documents"])
api_router.include_router(generation.router, tags=["generation"])
