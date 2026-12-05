"""Factory: choose the Document class by file extension. New formats are registered, not hard-coded."""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from smart_docs.document import Document, ImageDocument, TextDocument
from smart_docs.ocr import OcrEngine, TesseractAdapter

Creator = Callable[[Path], Document]


class DocumentFactory:
    """Choose a document creator by its file extension."""

    def __init__(self, ocr: OcrEngine | None = None):
        engine = TesseractAdapter() if ocr is None else ocr
        self._creators: dict[str, Creator] = {}
        for extension in (".txt", ".md"):
            self.register(extension, TextDocument)
        for extension in (".png", ".jpg", ".jpeg", ".tif", ".tiff"):
            self.register(extension, lambda path: ImageDocument(path, engine))

    def register(self, extension: str, creator: Creator) -> None:
        self._creators[extension.lower()] = creator

    def create(self, path: str | Path) -> Document:
        path = Path(path)
        creator = self._creators.get(path.suffix.lower())
        if creator is None:
            raise ValueError(f"Unsupported document extension: {path.suffix}")
        return creator(path)
