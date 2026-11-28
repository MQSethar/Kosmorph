"""Imports all built-in modules so their @register_action decorators execute."""

from . import converters, file_ops, image_tools, organizer, pdf_tools, spreadsheets

__all__ = [
    "converters",
    "file_ops",
    "image_tools",
    "organizer",
    "pdf_tools",
    "spreadsheets",
]
