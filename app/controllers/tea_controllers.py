import logging
from fastapi import Response, status
from app.services.tea_services import TeaService
from app.schemas.tea_schema import TeaCreate, ApiResponseEnvelope


logger = logging.getLogger(__name__)


class TeaController:
    """Orchestration & Presentation formatting layer."""
    
    @staticmethod
    async def handle_tea_create(tea_payload: TeaCreate, response: Response) -> ApiResponseEnvelope:
        logger.info("Creating new tea profile", extra={"tea_name": tea_payload.name})
        
        # Pass the payload directly down to the business logic layer
        new_tea = await TeaService.create_tea(tea_payload)
        
        response.status_code = status.HTTP_201_CREATED
        return ApiResponseEnvelope(
            success=True,
            status_code=status.HTTP_201_CREATED,
            message="New tea profile registered successfully.",
            data=new_tea
        )
            
    @staticmethod
    async def handle_get_all_teas(response: Response) -> ApiResponseEnvelope:
        # Call out to the core service layer for the data logic
        all_teas = await TeaService.get_all_teas()
        
        response.status_code = status.HTTP_200_OK
        return ApiResponseEnvelope(
            success=True,
            status_code=status.HTTP_200_OK,
            message="All teas fetched successfully.",
            data={"teas": all_teas, "total_items": len(all_teas)}
        )
    
    @staticmethod
    async def handle_get_tea_by_id(tea_id: str, response: Response) -> ApiResponseEnvelope:
        # Call out to the core service layer for data logic
        tea = await TeaService.get_single_tea_by_id(tea_id=tea_id)
        
        response.status_code = status.HTTP_200_OK
        return ApiResponseEnvelope(
            success=True,
            status_code=status.HTTP_200_OK,
            message="Tea fetched successfully.",
            data=tea
        )
        
    @staticmethod
    async def handle_tea_update(tea_id: str, update_payload: TeaCreate, response: Response) -> ApiResponseEnvelope:
        updated_tea = await TeaService.update_tea_by_id(tea_id=tea_id, update_data=update_payload)
        
        response.status_code = status.HTTP_200_OK
        return ApiResponseEnvelope(
            success=True,
            status_code=status.HTTP_200_OK,
            message="Tea profile updated successfully.",
            data=updated_tea
        )
    
    @staticmethod
    async def handle_tea_delete(tea_id: str, response: Response) -> ApiResponseEnvelope:
        deleted_tea = await TeaService.delete_tea(tea_id=tea_id)
        
        response.status_code = status.HTTP_200_OK
        return ApiResponseEnvelope(
            success=True,
            status_code=status.HTTP_200_OK,
            message="Tea profile deleted successfully.",
            data=deleted_tea,
        )
         