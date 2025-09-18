
class HttpUnoprocessableEntityError(Exception):

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.status_code = 422
        self.name = "UnoProcessableEntity"
        self.message = message