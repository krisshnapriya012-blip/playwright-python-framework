
import logging
from pathlib import Path


def get_logger(name):
    if logging.getLogger().handlers:
        return logging.getLogger(name)
    log_file = Path(__file__).parent.parent / "reports" / "automation.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ],
    )

    return logging.getLogger(name)
