"""
Code-RAG Pro — central logging configuration.

Each module gets its own logger via `logging.getLogger(__name__)`,
the root logger is configured by this module.

Usage:
    from logging_config import setup_logging
    setup_logging(level="INFO")
    # in any module:
    logger = logging.getLogger(__name__)
    logger.info("Mesaj")

    # With JSON format:
    setup_logging(level="INFO", json_format=True)

Author: Selim Keskin
"""

import json
import logging
import sys
import traceback
from pathlib import Path
from typing import Any, Dict, Optional

_LOG_FORMAT = "%(asctime)s [%(levelname)-8s] %(name)s:%(lineno)d — %(message)s"
_AUDIT_FORMAT = "%(asctime)s [AUDIT      ] %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

_DEFAULT_HANDLERS: bool = False
_audit_logger: Optional[logging.Logger] = None


class JSONFormatter(logging.Formatter):
    """JSON-format log handler — for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        log_data: Dict[str, Any] = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info and record.exc_info[0] is not None:
            log_data["exception"] = {
                "type": record.exc_info[0].__name__,
                "message": str(record.exc_info[1]),
                "traceback": traceback.format_exception(*record.exc_info),
            }

        if record.threadName:
            log_data["thread"] = record.threadName

        if hasattr(record, "request_id"):
            log_data["request_id"] = record.request_id

        if hasattr(record, "extra_data"):
            log_data["extra"] = record.extra_data

        return json.dumps(log_data, ensure_ascii=False, default=str)


def setup_logging(
    level: str = "INFO",
    log_file: Optional[str] = None,
    log_dir: str = "./logs",
    json_format: bool = False,
) -> None:
    """Configure the root logger.

    Args:
        level: Log seviyesi (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        log_file: log file path (stdout only when None).
        log_dir: log directory (when a file is created).
        json_format: True ise JSON format log kullan.
    """
    global _DEFAULT_HANDLERS

    root = logging.getLogger()
    root.setLevel(getattr(logging, level.upper(), logging.INFO))

    # clear existing handlers (for reconfiguration)
    if _DEFAULT_HANDLERS:
        root.handlers.clear()

    formatter: logging.Formatter = (
        JSONFormatter(datefmt=_DATE_FORMAT) if json_format else logging.Formatter(_LOG_FORMAT, datefmt=_DATE_FORMAT)
    )

    # Console handler
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(getattr(logging, level.upper(), logging.INFO))
    console.setFormatter(formatter)
    root.addHandler(console)

    # File handler (opsiyonel)
    if log_file:
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(Path(log_dir) / log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        root.addHandler(file_handler)

    _DEFAULT_HANDLERS = True


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """Return a logger; apply default configuration if the root logger is not set up.

    Args:
        name: logger name (falls back to __name__ when None).

    Returns:
        Configured logger.
    """
    if not _DEFAULT_HANDLERS:
        setup_logging(level="INFO")
    return logging.getLogger(name or __name__)


def get_audit_logger() -> logging.Logger:
    """Return the audit logger — uses a separate format for critical operations.

    Returns:
        Audit logger (INFO level, custom format).
    """
    global _audit_logger
    if _audit_logger is not None:
        return _audit_logger
    _audit_logger = logging.getLogger("audit")
    _audit_logger.setLevel(logging.INFO)
    if not _audit_logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter(_AUDIT_FORMAT, datefmt=_DATE_FORMAT))
        _audit_logger.addHandler(handler)
    return _audit_logger


def audit_log(action: str, detail: str, source: Optional[str] = None) -> None:
    """Write a critical operation to the audit log.

    Args:
        action: operation type (auth_failure, auth_success, token_blacklist, config_change, etc.).
        detail: operation details.
        source: Source (IP adresi, endpoint, v.b.).
    """
    al = get_audit_logger()
    prefix = f"[{source}] " if source else ""
    al.info(f"{prefix}{action}: {detail}")
