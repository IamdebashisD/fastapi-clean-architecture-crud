import logging
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from app.routes.tea_routes import router as tea_router
from app.schemas.tea_schema import ApiResponseEnvelope
from app.exceptions.domain_exceptions import (
    BadRequestError,
    DuplicateResourceError,
    ResourceNotFoundError
)


logger = logging.getLogger(__name__)

app = FastAPI(title="Enterprise Scalable API", version="1.0.0")


@app.exception_handler(BadRequestError)
async def bad_request_handler(request: Request, exc: BadRequestError):
    envelope = ApiResponseEnvelope(
        success=False,
        status_code=status.HTTP_400_BAD_REQUEST,
        message=str(exc),
        error={
            "error_code": exc.error_code,
            "validation_context": exc.details,
        }
    )
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=envelope.model_dump()
    )

@app.exception_handler(DuplicateResourceError)
async def duplicate_resource_handler(request: Request, exc: DuplicateResourceError):
    envelope = ApiResponseEnvelope(
        success=False,
        status_code=status.HTTP_409_CONFLICT,
        message=str(exc),
        error={
            "invalid_field": exc.field,
            "conflicting_value": exc.value
        }
    )
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content=envelope.model_dump()
    )

@app.exception_handler(ResourceNotFoundError)
async def not_found_handler(request: Request, exc: ResourceNotFoundError):
    envelope = ApiResponseEnvelope(
        success=True,
        status_code=status.HTTP_404_NOT_FOUND,
        message=str(exc),
        error={
            "resource_name": exc.resource_name,
            "resource_id": exc.resource_id,
        }
    )
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content=envelope.model_dump()
    )

@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandle server error occurred")
    envelope = ApiResponseEnvelope(
        success=False,
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        message="An unexpected internal server error occurred.",
        error={"error_code": "INTERNAL_SERVER_ERROR"},
    )
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=envelope.model_dump(),
    )


app.include_router(tea_router)

@app.get("/")
async def root():
    return {'status': 'Healthy'}