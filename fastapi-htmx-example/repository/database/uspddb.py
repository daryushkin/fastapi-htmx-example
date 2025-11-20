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
  SELECT_USPDS_SCRIPT = "SELECT * FROM uspds"
  CREATE_USPD_SCRIPT = "INSERT INTO uspds (address, access_level, password) VALUES (?,?,?);"
  UPDATE_USPD_SCRIPT = "UPDATE uspds SET address=?, access_level=?, password=? WHERE id = ?;"
  DELETE_USPD_SCRIPT = "DELETE from uspds WHERE id=?;"


  def __init__(self, db_name):
    self._db_name = db_name
    if not check_db_exists(db_name):
      try:
        self._conn = sqlite3.connect(db_name)
        log.debug("Created new database '{db_name}'.")

        self._cur = self._conn.cursor()
        self._cur.execute(self.CREATE_USPDS_TABLE_SCRIPT)
        self._cur.execute(self.CREATE_USPD_SCRIPT, ("not defined", "not defined", "not defined"))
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
    self._cur.execute(self.CREATE_USPD_SCRIPT, (address, access_level, password))
    self._conn.commit()
    return True


  def get_all(self) -> list[UspdModel] | None:
    props: tuple[int, str, str, str]
    uspds: list[UspdModel] = []

    try:
      self._cur.execute(self.SELECT_USPDS_SCRIPT)
      rows = self._cur.fetchall()
      for row in rows:
        props = (row[0], row[1], row[2], row[3])
        uspd = UspdModel(props)
        uspds.append(uspd)
      return uspds

    except Exception as err:
      log.error("Failed getting uspd's info: ", err)
      return None


  def create(self, uspd) -> UspdModel | None:
    try:
      with sqlite3.connect(self._db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(self.CREATE_USPD_SCRIPT, (uspd.address, uspd.access_level, uspd.password))
        return uspd

    except sqlite3.Error as err:
      raise ValueError(err.args[0])


  def update(self, uspd) -> UspdModel | None:
    try:
      with sqlite3.connect(self._db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(self.UPDATE_USPD_SCRIPT, (uspd.address, uspd.access_level, uspd.password, uspd.id))
        return uspd

    except sqlite3.Error as err:
      raise ValueError(err.args[0])






    # try:
    #   self._cur.execute(self.UPDATE_USPD_SCRIPT,
    #                     (uspd.address, uspd.access_level, uspd.password, uspd.id))
    #   self._conn.commit()
    #   return uspd
    #
    # except Exception as err:
    #   raise ValueError(err.args[0])


  def delete(self, uspd_id) -> None:
    try:
      with sqlite3.connect(self._db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(self.DELETE_USPD_SCRIPT, (uspd_id,))
        return None

    except sqlite3.Error as err:
      raise ValueError(err.args[0])






    # try:
    #   self._cur.execute(self.UPDATE_USPD_SCRIPT,
    #                     (uspd.address, uspd.access_level, uspd.password, uspd.id))
    #   self._conn.commit()
    #   return uspd
    #
    # except Exception as err:
    #   raise ValueError(err.args[0])
