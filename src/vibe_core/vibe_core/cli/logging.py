# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

import logging
import logging.handlers
import pathlib
import re

from rich.logging import RichHandler

FORMAT = "%(asctime)s - %(levelname)-7s - %(message)s"
LOGGER = logging.getLogger("farmvibes-ai")
LOG_PATH = pathlib.Path.home() / ".cache" / "farmvibes-ai"
ANSI_ESCAPE_PAT = re.compile(r"\x1B[@-_][0-?]*[ -/]*[@-~]")


class PlainFormatter(logging.Formatter):
    FORMATTER = logging.Formatter(FORMAT)

    def format(self, record: logging.LogRecord):
        return ANSI_ESCAPE_PAT.sub("", self.FORMATTER.format(record))


def setup_logging(name: str):
    LOGGER.setLevel(logging.DEBUG)

    # console handler:
    console_handler = RichHandler(
        show_path=False,
        omit_repeated_times=False,
        rich_tracebacks=True,
    )
    console_handler.setLevel(logging.INFO)
    LOGGER.addHandler(console_handler)

    logfile = LOG_PATH / f"farmvibes-ai-{name}.log"
    if not logfile.parent.exists():
        logfile.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.handlers.RotatingFileHandler(
        logfile, maxBytes=1024 * 1024 * 10, backupCount=5
    )
    file_handler.setFormatter(PlainFormatter())
    file_handler.setLevel(logging.DEBUG)
    LOGGER.addHandler(file_handler)
    return logfile


def set_log_level(log_level: str):
    for handler in LOGGER.handlers:
        if isinstance(handler, RichHandler):
            handler.setLevel(logging._nameToLevel[log_level.upper()])


def log(to_print: str, level: str = "info"):
    level = level.lower()
    if level == "info":
        LOGGER.info(to_print)
    elif level == "warning":
        LOGGER.warning(to_print)
    elif level == "error":
        LOGGER.error(to_print)
    elif level == "debug":
        LOGGER.debug(to_print)
    else:
        raise ValueError("Unknown log level")


def log_subprocess(binary: str, to_print: str, level: str = "debug"):
    logger = LOGGER.getChild(f"subprocess.{binary}")
    logger.setLevel(logging.DEBUG)
    # The child logger usually propagates to the parent logger (LOGGER),
    # so we don't need to configure handlers here unless we want specific behavior for subprocesses.
    logger.log(logging._nameToLevel[level.upper()], f"{binary}: {to_print}")
