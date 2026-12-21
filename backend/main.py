# from fastapi import FastAPI

# from backend.api.chat import router as chat_router

# app = FastAPI(
#     title="AI Customer Support Assistant",
#     description="TechStore AI Customer Support API",
#     version="1.0.0"
# )

# app.include_router(chat_router)

# @app.get("/")
# def home():
#     return {
#         "message": "TechStore AI Customer Support API is running"
#     }

# @app.get("/health")
# def health_check():
#     return {
#         "status": "healthy"
#     }


from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.api.chat import router as chat_router
from backend.rag.initialize_knowledge_base import initialize_knowledge_base


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Initializing TechStore knowledge base...")

    initialize_knowledge_base()

    print("TechStore knowledge base is ready.")

    yield


app = FastAPI(
    title="AI Customer Support Assistant",
    description="TechStore AI Customer Support API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "TechStore AI Customer Support API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
