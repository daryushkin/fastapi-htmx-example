import logging
from typing import Any

from conf.config import settings
from repository.database.uspddb import UspdDatabase
from repository.models.uspd import UspdModel

# from repository.models import UspdModel

log = logging.getLogger("repo")


def singleton(class_):
    instances = {}

    def getinstance(*args, **kwargs):
        if class_ not in instances:
            instances[class_] = class_(*args, **kwargs)
        return instances[class_]

    return getinstance


@singleton
class UspdsRepository:

  def __init__(self):
    self._USPDS_DB_FILE = settings.USPDS_DB_FILE if settings.REGIME_MOCK else '/opt/uspds.db'

    try:
      UspdDatabase(db_name=self._USPDS_DB_FILE)

    except Exception as err:
      log.error(f"Failed init 'USPD' database: {err}")
      raise err


  def get_data(self) -> list[UspdModel] | None:
    uspds: list[UspdModel] = []
    try:
      db = UspdDatabase(db_name=self._USPDS_DB_FILE)
      uspds = db.get_data()
      return uspds

    except Exception as err:
      log.error(f"Error get USPD data from DB: {err}")
      return None
