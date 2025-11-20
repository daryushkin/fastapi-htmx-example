#!/usr/bin/python3 -u

import logging
import logging.config
import uvicorn
import yaml
from yaml import CLoader

from conf.config import settings
from service.core.provider import Provider

CFG_DIR = "./conf/"
log = logging.getLogger("main")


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

  uvicorn.run(
    Provider.new_service(),
    host=settings.UVICORN_HOST,
    port=settings.UVICORN_PORT,
  )
  log.debug("Program end")
