import logging, json
from http.client import HTTPResponse
from optparse import Values

from fastapi import APIRouter, Request
from starlette import status
from starlette.responses import HTMLResponse, FileResponse, RedirectResponse, Response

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


def send_error(request: Request, error: str, code: int):
  """ Method provides transfer of error with specific description and status code """
  log.error(error)
  args = {
    "request": request,
    "error": error
  }
  response = Templates.TemplateResponse("info.html", args)
  response.status_code = code
  return response


@public_api.get("/favicon.ico", include_in_schema=False)
async def favicon():
  return FileResponse('static/favicon.ico')


@public_api.get("/", tags=["home"], response_class=HTMLResponse)
@public_api.get("/index", tags=["home"], response_class=HTMLResponse)
async def index(request: Request):
  return Templates.TemplateResponse('index.html', {
    "request": request,
    "title": 'Index'
  })


# @public_api.get("/settings/uspd", response_class=HTMLResponse)
@public_api.get("/settings/uspd", tags=["uspd"])
async def uspd_settings(request: Request):
  uspd_list: list[UspdModel] | None = UspdsRepository().get_all()
  if not uspd_list is None:
    args = {
      "request": request,
      "title": 'USPD settings',
      "uspds": uspd_list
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
async def create_uspd(request: Request, uspd: Uspd):
  try:
    uspd = UspdsRepository().create(uspd)
    if not uspd is None:
      uspd_list: list[UspdModel] | None = UspdsRepository().get_all()
      args = {
        "request": request,
        "title": 'USPD settings',
        "uspds": uspd_list,
      }
      response = Templates.TemplateResponse("uspd_settings.html", args)
      response.headers['HX-Trigger'] = json.dumps({"showMessage": "УСПД успешно зарегистрировано"})
      return response

  except Exception as err:
    response = RedirectResponse(url="/settings/uspd",
                                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                                headers={
                                  "HX-Trigger": json.dumps({"showMessage": err})
                                },)
    return response


@public_api.put("/settings/uspd", tags=["uspds"])
async def update_uspd(request: Request, uspd: Uspd):
  log.info(uspd)
  try:
    uspd = UspdsRepository().update(uspd)
    if not uspd is None:
      uspd_list: list[UspdModel] | None = UspdsRepository().get_all()
      args = {
        "request": request,
        "title": 'USPD settings',
        "uspds": uspd_list,
      }
      response = Templates.TemplateResponse("uspd_settings.html", args)
      response.headers['HX-Trigger'] = json.dumps({"showMessage": "Настройки УСПД успешно сохранены"})
      return response

      # response = RedirectResponse(url="/settings/uspd",
      #                             status_code=status.HTTP_204_NO_CONTENT,
      #                             headers={
      #                               "HX-Trigger": json.dumps({"showMessage": "Настройки УСПД успешно сохранены"}),
      #                             },
      #                             )
      # return response

  except Exception as err:
    response = RedirectResponse(url="/settings/uspd",
                                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                                headers={
                                  "HX-Trigger": json.dumps({"showMessage": err})
                                },)
    return response


@public_api.delete("/settings/uspd/{uspd_id}", tags=["uspds"])
async def delete_uspd(request: Request, uspd_id: int):
  try:
    uspd = UspdsRepository().delete(uspd_id)
    if not uspd is None:
      args = {
        "request": request,
        "title": 'USPD settings',
      }
      response = Templates.TemplateResponse("uspd_settings.html", args)
      response.headers['HX-Trigger'] = json.dumps({"showMessage": "УСПД удалено"})
      return response

  except Exception as err:
    args = {
      "request": request,
      "title": 'USPD settings',
    }
    response = Templates.TemplateResponse("uspd_settings.html", args)
    response.headers['HX-Trigger'] = json.dumps({"showMessage": ValueError(err.args[0])})
    return response

    # response = RedirectResponse(url="/settings/uspd",
    #                             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #                             headers={
    #                               "HX-Trigger": json.dumps({"showMessage": ValueError(err.args[0])})
    #                             },)
    # return response


@public_api.get("/settings/general", response_class=HTMLResponse)
async def general_settings(request: Request):
  args = {
    "request": request,
    "title": 'General settings',
  }
  return Templates.TemplateResponse("general_settings.html", args)


# @public_api.put("/test", tags=["data"])
# # async def test(request: Request, uspd: tuple[int, str, str, str]):
# async def test(request: Request):
#   try:
#     # data = json.load(request.body())
#     # log.info(data["id"])
#     # data = request.form.get('id')
#     # data = request.values
#     # data = json.load(request.headers.values().pop(6))
#     # log.info(data)
#     return "JSON Received!"
#
#   except Exception as err:
#     return err

