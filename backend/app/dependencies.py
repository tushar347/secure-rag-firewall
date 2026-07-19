from typing import Annotated

from fastapi import Depends, Request


def get_request_context(request: Request) -> dict:
    return {
        "path": request.url.path,
        "method": request.method,
        "client": request.client.host if request.client else None,
    }


RequestContext = Annotated[dict, Depends(get_request_context)]
