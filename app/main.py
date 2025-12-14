from fastapi import FastAPI
from app.api.v1.pages import router as pages_router
from app.api.v1.posts import router as posts_router
from app.core.database import get_database
from app.core.mongo_indexes import create_indexes

app = FastAPI(
    title="LinkedIn Insights Service",
    description="Microservice to fetch and store LinkedIn Page insights",
    version="1.0.0"
)

# Register routers
app.include_router(pages_router, prefix="/api/v1/pages", tags=["Pages"])
app.include_router(posts_router, prefix="/api/v1/posts", tags=["Posts"])


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "OK"}
def startup_event():
    db = get_database()
    create_indexes(db)
