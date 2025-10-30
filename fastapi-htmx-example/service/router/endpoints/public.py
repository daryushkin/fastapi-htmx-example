import logging
from fastapi import APIRouter, Request
from starlette import status
from starlette.responses import HTMLResponse, FileResponse, RedirectResponse

from conf.config import settings
from repository.models import UspdModel
# from repository.models import UspdModel
from repository.uspds import UspdsRepository
from service.core.templates import Templates
from service.dto import Uspd

log = logging.getLogger("router")

public_api = APIRouter(
    # prefix=settings.API_VERSION,
    prefix='',
)


@public_api.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse('static/favicon.ico')


# @public_api.get("/modal", response_class=HTMLResponse)


@public_api.get("/settings/uspd", response_class=HTMLResponse)
async def uspd_settings(request: Request):
    uspd_list = UspdsRepository().get_data()
    if not uspd_list is None:
        args = {
            "request": request,
            "title": 'USPD settings',
            "uspd": uspd_list[0]
        }
        return Templates.TemplateResponse("uspd_settings.html", args)

    else:
        error = "Error while receiving USPD parameters."
        log.error(error)
        response = Templates.TemplateResponse('index.html', {
            "request": request,
            "page": "Login Page",
            "warning": error
        })
        response.status_code = status.HTTP_400_BAD_REQUEST
        return response


@public_api.post("/settings/uspd", tags=["uspds"])
async def update_uspd_settings(request: Request, uspd: Uspd):
# async def update_uspd_settings(request: Request):

    my_value = uspd
    log.info(my_value)


# (access_token, error) = Session().login(user)

    response = RedirectResponse(url="/settings/uspd", status_code=status.HTTP_200_OK)
    return response


@public_api.get("/", tags=["home"], response_class=HTMLResponse)
@public_api.get("/index", tags=["home"], response_class=HTMLResponse)
async def index(request: Request):
    return Templates.TemplateResponse('index.html', {
        "request": request,
        "title": 'Index'
    })


@public_api.post("/example")
async def test(request: Request):
    # my_value = request.headers.values()

    address = request.query_params.get("address")
    log.info(address)
    password = request.query_params.get('password')
    log.info(password)

    response = RedirectResponse(url="/settings/uspd", status_code=status.HTTP_200_OK)
    return response
