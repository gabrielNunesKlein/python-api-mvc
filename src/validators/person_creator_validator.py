from pydantic import BaseModel, constr, ValidationError
from src.views.http_types.http_request import HttpResquest
from src.errors.error_type.http_unoprocessable_entity import HttpUnoprocessableEntityError

def person_creator_validator(http_request: HttpResquest) -> None:

    class BodyData(BaseModel):
        first_name: constr(min_length=1) # type: ignore
        last_name: constr(min_length=1) # type: ignore
        age: int #= None
        pet_id: int

    try:
        BodyData(**http_request.body)

    except ValidationError as e:
        raise HttpUnoprocessableEntityError(e.errors())

