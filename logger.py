import logging
import os
from datetime import datetime


def get_logger(landscape: str, log_dir: str = "logs") -> logging.Logger:
    """Return a logger that writes to logs/<landscape>/YYYY-MM-DD_HH-MM-SS.log."""
    folder = os.path.join(log_dir, landscape)
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_file = os.path.join(folder, f"{timestamp}.log")

    logger = logging.getLogger(f"imt.{landscape}")
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S")

        fh = logging.FileHandler(log_file, encoding="utf-8")
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(fmt)

        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        ch.setFormatter(fmt)

        logger.addHandler(fh)
        logger.addHandler(ch)

    return logger
