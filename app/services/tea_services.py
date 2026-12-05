import uuid
from typing import List, Optional
from app.schemas.tea_schema import TeaBase, TeaCreate
from app.exceptions.domain_exceptions import DuplicateResourceError, ResourceNotFoundError, BadRequestError

# Simulating an in-memory database array
_mock_database_teas: List[dict] = [
    {'id': '1723894723', 'name': 'Matcha', 'origin': 'Japan'},
    {'id': '1217362189', 'name': 'Darjeeling', 'origin': 'India'},
]

ALLOWED_COUNTRIES = {"india", "japan", "",  "taiwan", "america"}


class TeaService:
    """Core Business Logic Layer."""
    
    @staticmethod
    async def create_tea(tea_data: TeaCreate) -> TeaBase:
        """Saves a new tea record to the data layer."""
        
        if tea_data.origin.lower() not in ALLOWED_COUNTRIES:
            raise BadRequestError(
                message=f"We do not support importing tea from '{tea_data.origin}'.",
                error_code="UNSUPPORTED_TEA_ORIGIN",
                details={
                    "submitted_origin": tea_data.origin,
                    "allowed_regions": list(ALLOWED_COUNTRIES)
                }
            )
            
        # Convert the incoming Pydantic object into a raw dictionary for our mock DB
        new_tea_dict = tea_data.model_dump()
        formatted_name = new_tea_dict['name'].title()
        formatted_origin = new_tea_dict['origin'].title()
        
        for existing_tea in _mock_database_teas:
            if existing_tea['name'] == formatted_name:
                raise DuplicateResourceError(
                    message=f"A tea named '{formatted_name}' already exists.",
                    field="name",
                    value=formatted_name,
                )
                
        new_tea_dict = {
            "id": str(uuid.uuid4()),
            "name": formatted_name,
            "origin": formatted_origin,
        }
        
        _mock_database_teas.append(new_tea_dict)
        # Return the validated pydantic model instance back to the orchestration layer
        return TeaBase(**new_tea_dict)
    
    @staticmethod
    async def get_all_teas() -> List[TeaBase]:
        """Fetches all tea records from the database layers."""
        # Convert raw dictionaries into a clean list of validation Pydantic objects
        return [TeaBase(**tea) for tea in _mock_database_teas]
    
    @staticmethod
    async def get_single_tea_by_id(tea_id: str) -> Optional[TeaBase]:
        # Pure python business logic / DB communication
        for tea_data in _mock_database_teas:
            if tea_data['id'] == tea_id:
                # Turn raw data into validate object structure
                return TeaBase(**tea_data)
            
        raise ResourceNotFoundError(
            message=f"Tea profile with ID '{tea_id}' does not exist.",
            resource_name="Tea",
            resource_id=tea_id,
        )
    
    @staticmethod
    async def update_tea_by_id(tea_id: str, update_data: TeaCreate) -> TeaBase:
        """Updates an existing tea record in the data layer."""
        updated_tea_dict = update_data.model_dump()
        
        formatted_origin = updated_tea_dict['origin'].lower()
        
        if formatted_origin not in ALLOWED_COUNTRIES:
            raise BadRequestError(
                message=f"We do not support importing tea from '{formatted_origin}'.",
                error_code="UNSUPPORTED_TEA_ORIGIN",
                details={
                    "submitted_origin": formatted_origin,
                    "allowed_regions": list(ALLOWED_COUNTRIES)
                }
            )
            
        for index, existing_tea in enumerate(_mock_database_teas):
            if existing_tea['id'] == tea_id: 
                updated_tea_dict['id'] = tea_id
                _mock_database_teas[index] = updated_tea_dict
                return update_data
        
        # If the loop completes without finding the item, raise a domain exception
        raise ResourceNotFoundError(
            message=f"Cannot update. Tea profile with ID {tea_id} does not exist.",
            resource_name="Tea",
            resource_id=tea_id,
        )
    
    @staticmethod
    async def delete_tea(tea_id: str) -> TeaBase:
        """Removes a tea record from the data layer if it exists."""    
        found_index = None
        for index, tea_data in enumerate(_mock_database_teas):
            if tea_data['id'] == tea_id:
                found_index = index
                break

        if found_index is not None:
            raw_data = _mock_database_teas.pop(found_index)
            return TeaBase(**raw_data)
        
        raise ResourceNotFoundError(
            message=f"Cannot delete. Tea profile with ID '{tea_id}' does not exist.",
            resource_name="Tea",
            resource_id=tea_id,
        )
            