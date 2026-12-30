from fastapi import Depends, FastAPI

from app.db import Base, engine
from app.models import Target, CheckResult


def create_tables():
    Base.metadata.create_all(engine)

app = FastAPI(dependencies=[Depends(create_tables, scope="lifespan")])


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

