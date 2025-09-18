from src.controllers.interfaces.person_creator_controller import PersonCreatorControllerInterface
from src.validators.person_creator_validator import person_creator_validator
from .http_types.http_request import HttpResquest
from .http_types.http_response import HttpResponse
from .interfaces.view_interface import ViewInterface

class PersonCreatorView(ViewInterface):

    def __init__(self, controller: PersonCreatorControllerInterface) -> None:
        self.__controller = controller

    def handle(self, http_resquest: HttpResquest) -> HttpResponse:
        person_creator_validator(http_resquest)

        persoon_info = http_resquest.body
        body_response = self.__controller.create(persoon_info)
        
        return HttpResponse(status_code=201, body=body_response)

