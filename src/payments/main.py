import uvicorn
from fastapi import FastAPI

from payments.entrypoints.http.routes import payments_router


def create_app() -> FastAPI:
    app = FastAPI()
    return app

app = create_app()
app.include_router(payments_router, prefix="/api")


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
