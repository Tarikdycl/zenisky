import logging
import os
from logging.handlers import RotatingFileHandler

logger = logging.getLogger(__name__)

HONEYTOKEN = "znk_live_8f72a91c46b3e205"

def log_rejected_key(api_key):
    if api_key == HONEYTOKEN:
        logger.warning("HONEYTOKEN_TRIGGERED")
    elif api_key:
        logger.warning("INVALID_API_KEY")
    else:
        logger.warning("MISSING_API_KEY")


log_path = os.getenv("ZENISKY_SECURITY_LOG")

if log_path:
    handler = RotatingFileHandler(
        log_path,
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )

    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )
    )

    logger.addHandler(handler)