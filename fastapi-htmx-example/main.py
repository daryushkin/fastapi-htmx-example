#!/usr/bin/python3 -u

import logging
import logging.config
import uvicorn
import yaml
from yaml import CLoader

from conf.config import settings
from service.core.provider import Provider

#
# from conf.config import settings
# from service.repository import UsersRepository, TokenRepository
# from systemd import daemon as sd

# RES_DIR = "./conf/"
CFG_DIR = "./conf/"
# RES_DIR = "/usr/local/share/uspd/web-interface/"
# CFG_DIR = "/usr/local/etc/uspd/web-interface/"

# DEFAULT_USPD_USER_NAME = 'user'
# DEFAULT_USPD_USER_PASSWORD = '123456'
# DEFAULT_USPD_USER_ROLE = 'reader'
#
# DEFAULT_USPD_ADMIN_NAME = 'admin'
# DEFAULT_USPD_ADMIN_PASSWORD = '1234567890abcdef'
# DEFAULT_USPD_ADMIN_ROLE = 'configurator'

log = logging.getLogger("main")


# def create_user(login, password, desc, role):
#     try:
#         log.debug("initialize default user")
#         if not UsersRepository().create_user(login, password, desc, role):
#             log.debug(f"User '{login}' already exists")
#     except RuntimeError as err:
#         log.error(err)


def _load_log_config() -> any:
  with open(CFG_DIR + "log_config.yaml") as f:
    log_config = yaml.load(f, Loader=CLoader)

  with open(CFG_DIR + "config.yaml") as f:
    cfg = yaml.load(f, Loader=CLoader)
    if 'log_levels' in cfg:
      for k, v in cfg['log_levels'].items():
        if k in log_config['loggers']:
          log_config['loggers'][k]['level'] = v

  logging.config.dictConfig(log_config)
  return log_config


if __name__ == "__main__":
  log_config = _load_log_config()

  # log.debug("Initialize users database")
  # create_user(login=DEFAULT_USPD_USER_NAME, password=DEFAULT_USPD_USER_PASSWORD, desc="-x-w-r",
  #             role=DEFAULT_USPD_USER_ROLE)
  # create_user(login=DEFAULT_USPD_ADMIN_NAME, password=DEFAULT_USPD_ADMIN_PASSWORD, desc="xxwwrr",
  #             role=DEFAULT_USPD_ADMIN_ROLE)
  #
  # log.debug("Initialize tokens database")
  # TokenRepository()

  uvicorn.run(
    Provider.new_service(),
    host=settings.UVICORN_HOST,
    port=settings.UVICORN_PORT,
    # log_config=log_config,

    # root_path='/api/v1',
    # reload=True,
    # reload_dirs=["./", "conf"],
  )
  log.debug("Program end")
