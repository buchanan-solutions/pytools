# src/shared/logging/utils/utils.py

import logging

from pytools.logging.utils.resolve_log_level import resolve_log_level


def get_logger_levels() -> list[str]:
    return sorted(logging.getLevelNamesMapping().keys())


def is_valid_level(level: str | int) -> bool:
    try:
        resolve_log_level(level)
        return True
    except ValueError:
        return False
