from src.controllers.interfaces.pet_deleter_controller import PetDeleteerControllerInterface
from .http_types.http_request import HttpResquest
from .http_types.http_response import HttpResponse
from .interfaces.view_interface import ViewInterface

class PetDeleterView(ViewInterface):

    def __init__(self, controller: PetDeleteerControllerInterface) -> None:
        self.__controller = controller

    def handle(self, http_resquest: HttpResquest) -> HttpResponse:
        name = http_resquest.param["name"]
        self.__controller.delete(name)

        return HttpResponse(status_code=204)