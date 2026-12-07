import logging
import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

import app.db.init_db

from app.core.logging_config import configure_logging

from app.api.health import router as health_router
from app.api.transfers import router as transfers_router
from app.api.users import router as users_router
from app.api.wallets import router as wallets_router
from app.handlers.exception_handlers import register_exception_handlers
from app.api.ledger import router as ledger_router
from app.api.notifications import router as notifications_router
from app.api.funding import router as funding_router
from app.api.reconciliation import router as reconciliation_router


configure_logging()

app = FastAPI()


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

    logging.getLogger("app.requests").info(
        "HTTP request",
        extra={
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": duration_ms,
        },
    )
    return response

register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://16.171.57.116:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(users_router)
app.include_router(wallets_router)
app.include_router(transfers_router)
app.include_router(ledger_router)
app.include_router(notifications_router)
app.include_router(funding_router)
app.include_router(reconciliation_router)









