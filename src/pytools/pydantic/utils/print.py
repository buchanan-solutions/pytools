import json
from typing import Any, Optional, Union
from pydantic import BaseModel
from rich.console import Console
from rich.panel import Panel
from rich.pretty import Pretty


def pretty(obj: Any, *, console: Optional[Console] = None) -> None:
    """
    Pretty print any object using Rich's Pretty printer.
    
    Args:
        obj: Object to pretty-print
        console: Optional Rich Console; if None, creates a new one
    """
    console = console or Console()
    console.print(Pretty(obj, expand_all=True, indent_guides=True))


def pretty_console(
    obj: Any,
    *,
    console: Optional[Console] = None,
    title: str = "Object",
) -> None:
    """
    Pretty print any object to console with optional title.

    Args:
        obj: Object to print
        console: Optional Rich Console; if None, creates a new one
        title: Title for the output
    """
    console = console or Console()
    panel = Panel(
        Pretty(obj, expand_all=True, indent_guides=True),
        border_style="green",
        title=title,
        title_align="left",
        padding=(1, 2),
        expand=False,
    )
    console.print(panel)


def pretty_model(
    model: Union[BaseModel, dict],
    *,
    title: Optional[str] = None,
    console: Optional[Console] = None,
    panel: Optional[bool] = False,
) -> None:
    """
    Pretty print a Pydantic model or dict in a blue panel.

    Args:
        model: Pydantic model or dict to print
        console: Optional Rich Console; if None, creates a new one
        title: Title for the panel
    """
    console = console or Console()
    if isinstance(model, BaseModel):
        model_dict = model.model_dump()
        default_title = model.__class__.__name__ or "Unnamed"
    else:
        model_dict = model
        default_title = "Dict"
    
    print_obj = None
    if panel:
        print_obj = Panel(
            Pretty(model_dict, expand_all=True, indent_guides=True),
            border_style="blue",
            title=title or default_title,
            title_align="left",
            padding=(1, 2),
            expand=False,
        )
    else:
        print_obj = Pretty(model_dict, expand_all=True, indent_guides=True)
    
    console.print(print_obj)
