import logging
import sys

stdout_handler = logging.StreamHandler(sys.stdout)
stdout_handler.addFilter(lambda record: record.levelno < logging.WARNING)
stderr_handler = logging.StreamHandler(sys.stderr)
stderr_handler.setLevel(logging.WARNING)

logging.basicConfig(
    format="[%(levelname)s] %(asctime)s %(message)s",
    datefmt="%H:%M:%S",
    level=logging.INFO,
    handlers=[stdout_handler, stderr_handler],
)
log = logging.getLogger()
log.setLevel(logging.INFO)