from src.views.http_types.http_response import HttpResponse
from .error_type.http_bad_request import HttpBadRequestError
from .error_type.http_not_found import HttpNotFoundError
from .error_type.http_unoprocessable_entity import HttpUnoprocessableEntityError


def handle_errors(error: Exception) -> HttpResponse:
    if isinstance(error, HttpBadRequestError):
        return HttpResponse(
            status_code=error.status_code,
            body={ 
                "errors": [{
                    "title": error.name,
                    "detail": error.message
                }]
            }
        )
    
    if isinstance(error, HttpNotFoundError):
        return HttpResponse(
            status_code=error.status_code,
            body={ 
                "errors": [{
                    "title": error.name,
                    "detail": error.message
                }]
            }
        )
    
    if isinstance(error, HttpUnoprocessableEntityError):
        return HttpResponse(
            status_code=error.status_code,
            body={ 
                "errors": [{
                    "title": error.name,
                    "detail": error.message
                }]
            }
        )
    
    return HttpResponse(
        status_code=500,
        body={
            "errors": [{
                "title": "Server Error",
                "detail": str(error)
            }]
        }
    )