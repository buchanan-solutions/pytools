from typing import Optional, Union, Any
import json
import typer
from pydantic import BaseModel
from rich.console import Console
from logging import Logger
from rich.console import Console, ConsoleRenderable


from typing import Optional, Union
from logging import Logger

from rich.console import Console, ConsoleRenderable
from rich.text import Text
from shared.utils.print import pretty_console, pretty_model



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



def debug_print_model(
    model: Union[BaseModel, dict, list, Any],
    *,
    debug: bool = False,
    console: Optional[Console] = None,
    title: Optional[str] = None,
    logger: Optional[Logger] = None,
    log_level: Optional[str] = "DEBUG",
    **kwargs: Any,
) -> None:
    """
    Print a Pydantic model, dict, or list of models respecting rich and debug settings.

    Args:
        model: Pydantic model, dict, or list of models/dicts
        debug: Override debug flag
        console: Optional Rich console to use; if None, one is created
        logger: Optional Logger to use
        log_level: Log level for logger
    """
    if not debug:
        return

    # Determine object title
    object_title = title
    if not object_title:
        if isinstance(model, list):
            if model:
                if isinstance(model[0], BaseModel):
                    object_title = model[0].__class__.__name__
                elif isinstance(model[0], dict):
                    object_title = "Dict"
                else:
                    object_title = "Object"
            else:
                object_title = "List"
        elif isinstance(model, BaseModel):
            object_title = model.__class__.__name__
        elif isinstance(model, dict):
            object_title = "Dict"
        else:
            object_title = "Object"

    # TODO: Add logger support
    if console:
        if isinstance(model, list):
            if model and (isinstance(model[0], BaseModel) or isinstance(model[0], dict)):
                for i, item in enumerate(model):
                    pretty_model(item, title=object_title, console=console, panel=kwargs.get('panel', False))
            else:
                pretty_console(model, title=object_title, console=console)
        elif isinstance(model, (BaseModel, dict)):
            pretty_model(model, title=object_title, console=console, panel=kwargs.get('panel', False))
        else:
            pretty_console(model, title=object_title, console=console)
    else:
        print(f"{object_title}:")
        if isinstance(model, list):
            if model and isinstance(model[0], BaseModel):
                for i, item in enumerate(model):
                    print(f"Object {i+1}:")
                    print(item.model_dump_json(indent=2))
            else:
                print(json.dumps(model, indent=2, default=str))
        elif isinstance(model, BaseModel):
            print(model.model_dump_json(indent=2))
        elif isinstance(model, dict):
            print(json.dumps(model, indent=2, default=str))
        else:
            print(json.dumps(model, indent=2, default=str))
