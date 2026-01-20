import logging
from logging.handlers import RotatingFileHandler
import os


def setup_logger():
    log_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    log_dir = "logs"

    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 1. File Handler (Saves to disk, rotates at 5MB, keeps 5 old files)
    file_handler = RotatingFileHandler(
        f"{log_dir}/bot.log", maxBytes=5 * 1024 * 1024, backupCount=5
    )
    file_handler.setFormatter(log_formatter)

    # 2. Console Handler (Shows in 'docker logs' command)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_formatter)

    # Configure root logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger