# For larger applications, configure logging using logging.config.dictConfig().

import logging.config

def configure_logging():

    logging.config.dictConfig({

        "version": 1,

        "formatters": {
            "standard": {
                "format": (
                    "%(asctime)s | %(levelname)s | "
                    "%(name)s | %(message)s"
                )
            }
        },

        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "standard",
                "level": "INFO"
            },
            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "filename": "logs/app.log",
                "maxBytes": 1048576,
                "backupCount": 5,
                "formatter": "standard",
                "level": "INFO"
            }
        },

        "root": {
            "handlers": ["console", "file"],
            "level": "INFO"
        }
    })

# Call it before creating the Flask application:

from app.logging_config import configure_logging

configure_logging()

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()

# 2026-12-31 10:30:00 | INFO | app.routes.tasks | Task created
# 2026-12-31 10:31:00 | WARNING | app.routes.auth | Invalid login attempt
# 2026-12-31 10:32:00 | ERROR | app.services.tasks | Database operation failed