import logging

from conf.config import settings
from repository.database.uspddb import UspdDatabase
from repository.models.uspd import UspdModel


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


  def get_all(self) -> list[UspdModel] | None:
    """
    Возвращает список всех УСПД, зарегистрированных в БД.

    Args:

    Returns:
        Список всех УСПД.
    """

    try:
      db = UspdDatabase(db_name=self._USPDS_DB_FILE)
      uspds = db.get_all()
      return uspds

    except Exception as err:
      log.error(f"Error get USPD data from DB: {err}")
      return None


  def create(self, data) -> UspdModel | None:
    """
    Добавляет новое УСПД в БД.

    Args:
      data (object): Параметры УСПД.

    Returns:
      object: Созданное УСПД.
    """

    try:
      db = UspdDatabase(db_name=self._USPDS_DB_FILE)
      uspd = db.create(data)
      if uspd is not None:
        return uspd

    except Exception as err:
      raise ValueError(err.args[0])


  def update(self, data) -> UspdModel | None:
    try:
      db = UspdDatabase(db_name=self._USPDS_DB_FILE)
      uspd = db.update(data)
      if uspd is not None:
        return uspd

    except Exception as err:
      raise ValueError(err.args[0])


  def delete(self, uspd_id) -> UspdModel | None:
    try:
      db = UspdDatabase(db_name=self._USPDS_DB_FILE)
      db.delete(uspd_id)
      return None

    except Exception as err:
      raise ValueError(err.args[0])
