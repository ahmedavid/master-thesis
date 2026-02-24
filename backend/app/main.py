from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.sqlite import init_db
from app.db.neo4j import neo4j_driver
from app.routers import projects, documents, extraction, generation, knowledge_graph, simulation


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await neo4j_driver.connect()
    yield
    await neo4j_driver.close()


app = FastAPI(
    title="Test Script Generator",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(projects.router)
app.include_router(documents.router)
app.include_router(extraction.router)
app.include_router(generation.router)
app.include_router(knowledge_graph.router)
app.include_router(simulation.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
