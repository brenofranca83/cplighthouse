__version__ = "0.11.1"

import logging.config

LOG_FILENAME = "cplighthouse.log"
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "%(asctime)s:%(name)s:%(process)d:%(lineno)d "
            "%(levelname)s %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    "handlers": {
        "logfile": {
            "formatter": "default",
            "level": "ERROR",
            "class": "logging.handlers.RotatingFileHandler",
            "filename": LOG_FILENAME,
            "backupCount": 2,
        }
    },
    "loggers": {},
    "root": {
        "level": "INFO",
        "handlers": [
            "logfile",
        ],
    },
}
logging.config.dictConfig(LOGGING_CONFIG)
