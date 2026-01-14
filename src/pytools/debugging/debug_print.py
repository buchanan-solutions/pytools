from typing import Optional, Union
from logging import Logger
from rich.console import Console, ConsoleRenderable
from rich.text import Text

def debug_print(
    message: Union[str, ConsoleRenderable],
    style: Optional[str] = None,
    *,
    debug: bool = False,
    console: Optional[Console] = None,
    logger: Optional[Logger] = None,
    log_level: str = "DEBUG",
) -> None:
    if not debug:
        return

    # --- CASE 1: Rich console available ---
    if console:
        renderable = message
        if isinstance(message, str):
            renderable = Text(message, style=style)

        console.print(renderable)
        return

    # --- CASE 2: No console → extract plain text safely ---
    temp_console = Console(force_terminal=False, color_system=None, width=120)
    with temp_console.capture() as capture:
        temp_console.print(message)

    text = capture.get().rstrip()

    # --- CASE 3: Logger fallback ---
    if logger:
        logger.log(log_level, text)
    else:
        print(text)