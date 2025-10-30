import os
import sqlite3
import logging

from repository.models import UspdModel

log = logging.getLogger("db")


def check_db_exists(db_name: str) -> bool:
  return os.path.isfile(db_name)


class UspdDatabase:
  CREATE_USPDS_TABLE_SCRIPT = """
    CREATE TABLE uspds (
      id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
      address TEXT NOT NULL,
      access_level TEXT NOT NULL,
      password TEXT NOT NULL);
  """
  APPEND_FAKE_DATA_SCRIPT = "INSERT INTO uspds(address, access_level, password) VALUES (?,?,?);"


  def __init__(self, db_name):
    if not check_db_exists(db_name):
      try:
        self._conn = sqlite3.connect(db_name)
        log.debug("Created new database '{db_name}'.")

        self._cur = self._conn.cursor()
        self._cur.execute(self.CREATE_USPDS_TABLE_SCRIPT)
        self._cur.execute(self.APPEND_FAKE_DATA_SCRIPT, ("not defined", "not defined", "not defined"))
        self._conn.commit()
        log.info("Default data append to table 'uspds'")
        # conn.close()

      except Exception as err:
        log.debug(f"Failed init database: {err}")
        raise err

    else:
      self._conn = sqlite3.connect("file:{0}?mode=ro".format(db_name), uri=True)
      self._cur = self._conn.cursor()
      log.debug("Cursor to DB created")


  def append_fake_data(self, address: str, access_level: str, password: str) -> bool:
    self._cur.execute(self.APPEND_FAKE_DATA_SCRIPT, (address, access_level, password))
    self._conn.commit()
    return True


  def get_data(self) -> list[UspdModel] | None:
    # props: tuple[dict[int, str, str, str]]
    uspds: list[UspdModel] = []

    try:
      self._cur.execute("SELECT * FROM uspds")
      rows = self._cur.fetchall()
      for row in rows:
        uspd = UspdModel(row[0], row[1], row[2], row[3])
        uspds.append(uspd)

      return uspds

    except Exception as err:
      log.error("failed getting counter's info: ", err)
      return None