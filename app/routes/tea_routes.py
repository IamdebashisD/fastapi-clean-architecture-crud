from fastapi import APIRouter, Response, status
from app.controllers.tea_controllers import TeaController
from app.schemas.tea_schema import TeaCreate, ApiResponseEnvelope

router = APIRouter(prefix="/teas", tags=["Teas Managements"])

@router.post('', response_model=ApiResponseEnvelope, status_code=status.HTTP_201_CREATED)
async def create_tea(tea_payload: TeaCreate, response: Response):
    """HTTP endpoint to accept payload and pass it to orchestrations layers."""
    return await TeaController.handle_tea_create(tea_payload=tea_payload, response=response)

@router.get('', response_model=ApiResponseEnvelope)
async def get_all_teas(response: Response):
    """HTTP endpoint to retrieve all tea profiles."""
    return await TeaController.handle_get_all_teas(response=response)

@router.get('/{tea_id}', response_model=ApiResponseEnvelope)
async def get_tea_by_id(tea_id: str, response: Response):
    """HTTP endpoint to retrieve a single tea profile by ID."""
    return await TeaController.handle_get_tea_by_id(tea_id=tea_id, response=response)

@router.put('/{tea_id}', response_model=ApiResponseEnvelope, status_code=status.HTTP_200_OK)
async def update_tea(tea_id: str, update_payload: TeaCreate, response: Response):
    """HTTP endpoint wrapper for updating a specific tea record."""
    return await TeaController.handle_tea_update(tea_id=tea_id, update_payload=update_payload, response=response)

@router.delete('/{tea_id}', response_model=ApiResponseEnvelope)
async def delete_tea(tea_id: str, response: Response):
    """HTTP endpoint to delete a tea profile by ID."""
    return await TeaController.handle_tea_delete(tea_id=tea_id, response=response)
