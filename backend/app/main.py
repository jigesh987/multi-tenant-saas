from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine,Base
from app.models import user, organization, membership, project
from app.routers import auth,organization,project,member

app=FastAPI(title="Multi-Tenant SaaS Backend")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
app.include_router(auth.router)
app.include_router(organization.router)
app.include_router(project.router)
app.include_router(member.router)

@app.get("/")
def root():
    return {"message": "Multi-tenant FastAPI application is running!"}