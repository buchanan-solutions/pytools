import inspect
import logging


def child_logger_function(
    parent: logging.Logger | None = None, base_name: str | None = None
) -> logging.Logger:
    """
    Return a child logger with name parent.name + calling function name.
    If no parent is provided, defaults to __name__ + calling function name.
    """
    current = inspect.currentframe()
    if current is None or current.f_back is None:
        raise RuntimeError("Cannot determine caller frame for child logger name")
    caller = current.f_back
    func_name = caller.f_code.co_name

    base_logger = parent or logging.getLogger(
        base_name or caller.f_globals.get("__name__", "__main__")
    )
    return logging.getLogger(f"{base_logger.name}.{func_name}")
