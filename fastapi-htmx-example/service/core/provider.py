import logging
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from service.router import api

log = logging.getLogger("core")

tags_metadata = [
  {
    "name": "home",
    "description": "Main page",
  },
]


class Provider:
  @staticmethod
  def new_service():
    log.debug("init fastapi")

    app = FastAPI(openapi_tags=tags_metadata)

    for endpoint in api:
      log.debug(f"fastapi include endpoint: {endpoint.prefix}")
      app.include_router(endpoint)

    log.debug("fastapi mount static dir")
    app.mount("/static", StaticFiles(directory='./static', html=True), name='static')
    return app
