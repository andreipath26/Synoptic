"""Local document ingestion with a small, FeedItem-compatible contract.

The service deliberately keeps heavyweight parsers optional.  Text, Markdown,
HTML, CSV, and JSON use the standard library; PDF, DOCX, and ODT parsers are
loaded only when their corresponding extras are installed.
"""

from __future__ import annotations

import csv
import hashlib
import html
import importlib
import io
import json
import re
import subprocess
import tempfile
import tarfile
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping
from urllib.parse import quote

from app.services.rss import FeedItem, _hash_item


class DocumentError(ValueError):
    """Base error for deterministic document-ingestion failures."""


class DocumentDependencyError(DocumentError):
    """Raised when a supported format needs an uninstalled optional parser."""

    def __init__(self, kind: str, dependency: str) -> None:
        self.kind = kind
        self.dependency = dependency
        super().__init__(
            f"{kind.upper()} ingestion requires the optional '{dependency}' package. "
            f"Install it with: pip install {dependency}"
        )


class DocumentFormatError(DocumentError):
    """Raised when the requested format cannot be decoded or parsed."""


class UnsupportedDocumentError(DocumentFormatError):
    """Raised when a local file format is outside the supported set."""


@dataclass
class DocumentObservation(FeedItem):
    """A normal FeedItem with document-specific evidence locator metadata."""

    locator_metadata: dict[str, Any] = field(default_factory=dict)


def _text(value: Any) -> str:
    compact = re.sub(r"\s+", " ", str(value or "")).strip()
    return re.sub(r"\s+([,.;:!?])", r"\1", compact)


def _source_url(source_url: str | None, path: str | Path | None) -> str:
    if source_url:
        return str(source_url)
    if path is None:
        return "file://local-document"
    return "file://" + quote(str(Path(path).resolve()))


def _observation(
    title: Any,
    source_url: str,
    summary: Any,
    *,
    published_at: Any = None,
    locator_metadata: Mapping[str, Any] | None = None,
) -> DocumentObservation:
    clean_title = _text(title) or source_url
    clean_summary = _text(summary)
    return DocumentObservation(
        title=clean_title[:500],
        url=source_url,
        summary=clean_summary[:10_000],
        published_at=_text(published_at) or None,
        content_hash=_hash_item(source_url, clean_title, clean_summary),
        locator_metadata=dict(locator_metadata or {}),
    )


def _read_text(data: bytes | str, encoding: str) -> str:
    if isinstance(data, str):
        return data
    try:
        return data.decode(encoding)
    except UnicodeDecodeError as exc:
        raise DocumentFormatError(f"Document is not valid {encoding} text") from exc


class _HTMLTextParser:
    """Small dependency-free HTML-to-text parser."""

    def __init__(self) -> None:
        from html.parser import HTMLParser

        outer = self

        class Parser(HTMLParser):
            def __init__(self) -> None:
                super().__init__(convert_charrefs=True)
                self.parts: list[str] = []
                self.title_parts: list[str] = []
                self.heading_parts: list[str] = []
                self.skip_depth = 0
                self.in_title = False
                self.in_heading = False

            def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
                if tag in {"script", "style", "noscript", "template"}:
                    self.skip_depth += 1
                elif tag == "title":
                    self.in_title = True
                elif tag in {"h1", "h2", "h3"}:
                    self.in_heading = True
                elif tag in {"p", "div", "section", "article", "li", "br", "tr"}:
                    self.parts.append("\n")

            def handle_endtag(self, tag: str) -> None:
                if tag in {"script", "style", "noscript", "template"} and self.skip_depth:
                    self.skip_depth -= 1
                elif tag == "title":
                    self.in_title = False
                elif tag in {"h1", "h2", "h3"}:
                    self.in_heading = False
                    self.parts.append("\n")

            def handle_data(self, data: str) -> None:
                if self.skip_depth:
                    return
                value = _text(html.unescape(data))
                if not value:
                    return
                if self.in_title:
                    self.title_parts.append(value)
                    return
                self.parts.append(value + " ")
                if self.in_heading:
                    self.heading_parts.append(value)

        outer.parser = Parser()

    def parse(self, content: str) -> tuple[str, str, str]:
        self.parser.feed(content)
        body = _text(" ".join(self.parser.parts))
        title = _text(" ".join(self.parser.title_parts))
        heading = _text(" ".join(self.parser.heading_parts))
        return title, heading, body


def _text_document(data: bytes | str, source_url: str, *, kind: str, filename: str) -> list[DocumentObservation]:
    content = _read_text(data, "utf-8")
    lines = content.splitlines() or [content]
    title = Path(filename).stem or "Text document"
    if kind == "markdown":
        headings = [re.sub(r"^#+\s+", "", line).strip() for line in lines if re.match(r"^#{1,6}\s+", line)]
        title = headings[0] if headings else title
        content = re.sub(r"```.*?```", " ", content, flags=re.S)
        content = re.sub(r"!\[([^]]*)\]\([^)]*\)", r"\1", content)
        content = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", content)
        content = re.sub(r"^#{1,6}\s+", "", content, flags=re.M)
        content = re.sub(r"[*_~>`]", "", content)
    summary = _text(content)
    return [_observation(title, source_url, summary, locator_metadata={
        "document_type": kind,
        "locator_type": "line",
        "locator": f"lines 1-{max(1, len(lines))}",
        "line_start": 1,
        "line_end": max(1, len(lines)),
    })]


def _html_document(data: bytes | str, source_url: str, filename: str) -> list[DocumentObservation]:
    title, heading, body = _HTMLTextParser().parse(_read_text(data, "utf-8"))
    return [_observation(title or heading or Path(filename).stem, source_url, body, locator_metadata={
        "document_type": "html",
        "locator_type": "document",
        "locator": "body",
    })]


def _structured_title(record: Mapping[str, Any], index: int, kind: str) -> str:
    return _text(record.get("title") or record.get("name") or record.get("label") or record.get("id")) or f"{kind.upper()} record {index + 1}"


def _structured_summary(record: Mapping[str, Any]) -> str:
    for key in ("summary", "description", "abstract", "notes", "text", "content"):
        if record.get(key):
            return _text(record[key])
    return json.dumps(record, ensure_ascii=False, sort_keys=True)


def _records(payload: Any) -> list[tuple[Mapping[str, Any], str]]:
    if isinstance(payload, list):
        return [(record, f"$[{index}]") for index, record in enumerate(payload) if isinstance(record, Mapping)]
    if isinstance(payload, Mapping):
        for key in ("data", "results", "items", "records", "entries", "features"):
            value = payload.get(key)
            if isinstance(value, list):
                return [(record, f"$.{key}[{index}]") for index, record in enumerate(value) if isinstance(record, Mapping)]
        return [(payload, "$")]
    raise DocumentFormatError("JSON document must contain an object or an array of objects")


def _json_document(data: bytes | str, source_url: str) -> list[DocumentObservation]:
    try:
        payload = json.loads(_read_text(data, "utf-8"))
    except json.JSONDecodeError as exc:
        raise DocumentFormatError(f"Invalid JSON document: {exc.msg}") from exc
    result: list[DocumentObservation] = []
    for index, (record, path) in enumerate(_records(payload)):
        url = _text(record.get("url") or record.get("link") or f"{source_url}#record-{index + 1}")
        result.append(_observation(_structured_title(record, index, "json"), url, _structured_summary(record), published_at=record.get("published") or record.get("date") or record.get("updated"), locator_metadata={
            "document_type": "json",
            "locator_type": "json_path",
            "locator": path,
            "record_index": index,
        }))
    return result


def _csv_document(data: bytes | str, source_url: str) -> list[DocumentObservation]:
    reader = csv.DictReader(io.StringIO(_read_text(data, "utf-8")))
    if not reader.fieldnames:
        raise DocumentFormatError("CSV document has no header row")
    result: list[DocumentObservation] = []
    for index, raw in enumerate(reader):
        record = {str(key): value for key, value in raw.items() if key}
        url = _text(record.get("url") or record.get("link") or f"{source_url}#row-{index + 2}")
        result.append(_observation(_structured_title(record, index, "csv"), url, _structured_summary(record), published_at=record.get("published") or record.get("date") or record.get("timestamp"), locator_metadata={
            "document_type": "csv",
            "locator_type": "csv_row",
            "locator": f"row {index + 2}",
            "row": index + 2,
            "columns": list(reader.fieldnames),
        }))
    return result


def _optional_module(module_name: str, kind: str, dependency: str | None = None) -> Any:
    try:
        return importlib.import_module(module_name)
    except ImportError as exc:
        raise DocumentDependencyError(kind, dependency or module_name.split(".")[0]) from exc


def _ocr_document(data: bytes, source_url: str, filename: str) -> list[DocumentObservation]:
    """Extract text from an image with optional system Tesseract."""
    suffix = Path(filename).suffix or ".png"
    with tempfile.TemporaryDirectory(prefix="synoptic-ocr-") as directory:
        image_path = Path(directory) / f"input{suffix}"
        output_base = Path(directory) / "ocr"
        image_path.write_bytes(data)
        try:
            result = subprocess.run(
                ["tesseract", str(image_path), str(output_base), "-l", "eng"],
                capture_output=True, text=True, timeout=30, check=False,
            )
        except FileNotFoundError as exc:
            raise DocumentDependencyError("ocr", "tesseract-ocr") from exc
        except subprocess.SubprocessError as exc:
            raise DocumentFormatError(f"OCR failed: {exc}") from exc
        if result.returncode != 0:
            raise DocumentFormatError(f"OCR failed: {result.stderr.strip() or 'Tesseract returned an error'}")
        text_path = output_base.with_suffix(".txt")
        text = text_path.read_text(encoding="utf-8", errors="replace") if text_path.exists() else ""
    if not _text(text):
        raise DocumentFormatError("OCR completed but returned no text")
    return [_observation(Path(filename).stem or "OCR document", source_url, text, locator_metadata={
        "document_type": "image", "extraction": "ocr", "locator_type": "image", "locator": "full image",
    })]


def _pdf_document(data: bytes, source_url: str) -> list[DocumentObservation]:
    module = _optional_module("pypdf", "pdf")
    try:
        reader = module.PdfReader(io.BytesIO(data))
        result = []
        for index, page in enumerate(reader.pages):
            text = _text(page.extract_text() or "")
            if text:
                result.append(_observation(f"PDF page {index + 1}", f"{source_url}#page={index + 1}", text, locator_metadata={
                    "document_type": "pdf", "locator_type": "page", "locator": f"page {index + 1}", "page": index + 1,
                }))
        return result
    except Exception as exc:
        raise DocumentFormatError(f"Unable to parse PDF: {exc}") from exc


def _docx_document(data: bytes, source_url: str) -> list[DocumentObservation]:
    module = _optional_module("docx", "docx", "python-docx")
    try:
        document = module.Document(io.BytesIO(data))
        result = []
        for index, paragraph in enumerate(document.paragraphs):
            text = _text(paragraph.text)
            if text:
                result.append(_observation(f"DOCX paragraph {index + 1}", f"{source_url}#paragraph={index + 1}", text, locator_metadata={
                    "document_type": "docx", "locator_type": "paragraph", "locator": f"paragraph {index + 1}", "paragraph": index + 1,
                }))
        return result
    except Exception as exc:
        raise DocumentFormatError(f"Unable to parse DOCX: {exc}") from exc


def _odt_document(data: bytes, source_url: str) -> list[DocumentObservation]:
    module = _optional_module("odf.opendocument", "odt", "odfpy")
    try:
        from odf import text as odf_text
        from odf.teletype import extractText
        document = module.load(io.BytesIO(data))
        paragraphs = document.getElementsByType(odf_text.P)
        return [_observation(f"ODT paragraph {index + 1}", f"{source_url}#paragraph={index + 1}", extractText(paragraph), locator_metadata={
            "document_type": "odt", "locator_type": "paragraph", "locator": f"paragraph {index + 1}", "paragraph": index + 1,
        }) for index, paragraph in enumerate(paragraphs) if _text(extractText(paragraph))]
    except ImportError as exc:
        raise DocumentDependencyError("odt", "odfpy") from exc
    except Exception as exc:
        raise DocumentFormatError(f"Unable to parse ODT: {exc}") from exc


def _xlsx_document(data: bytes, source_url: str) -> list[DocumentObservation]:
    module = _optional_module("openpyxl", "xlsx", "openpyxl")
    try:
        workbook = module.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
        result = []
        for sheet in workbook.worksheets:
            rows = []
            for values in sheet.iter_rows(values_only=True):
                cells = [_text(value) for value in values if value is not None and _text(value)]
                if cells:
                    rows.append(" | ".join(cells))
            if rows:
                result.append(_observation(f"Spreadsheet: {sheet.title}", f"{source_url}#sheet={quote(sheet.title)}", "\n".join(rows), locator_metadata={
                    "document_type": "xlsx", "locator_type": "sheet", "locator": sheet.title, "sheet": sheet.title,
                }))
        return result
    except Exception as exc:
        raise DocumentFormatError(f"Unable to parse XLSX: {exc}") from exc


def _pptx_document(data: bytes, source_url: str) -> list[DocumentObservation]:
    module = _optional_module("pptx", "pptx", "python-pptx")
    try:
        presentation = module.Presentation(io.BytesIO(data))
        result = []
        for index, slide in enumerate(presentation.slides, start=1):
            text = _text(" ".join(shape.text for shape in slide.shapes if hasattr(shape, "text")))
            if text:
                result.append(_observation(f"Presentation slide {index}", f"{source_url}#slide={index}", text, locator_metadata={
                    "document_type": "pptx", "locator_type": "slide", "locator": f"slide {index}", "slide": index,
                }))
        return result
    except Exception as exc:
        raise DocumentFormatError(f"Unable to parse PPTX: {exc}") from exc


def _archive_document(data: bytes, source_url: str, filename: str) -> list[DocumentObservation]:
    result: list[DocumentObservation] = []
    suffix = Path(filename).suffix.casefold()
    try:
        if suffix == ".zip":
            archive = zipfile.ZipFile(io.BytesIO(data))
            members = [(info.filename, archive.read(info)) for info in archive.infolist() if not info.is_dir()]
        else:
            archive = tarfile.open(fileobj=io.BytesIO(data), mode="r:*")
            members = []
            for info in archive.getmembers():
                if info.isfile() and info.size <= 25 * 1024 * 1024:
                    handle = archive.extractfile(info)
                    if handle:
                        members.append((info.name, handle.read()))
        for member_name, member_data in members:
            try:
                nested = normalize_document(member_data, filename=member_name, source_url=f"{source_url}#{quote(member_name)}")
            except (UnsupportedDocumentError, DocumentDependencyError):
                continue
            for item in nested:
                item.locator_metadata.update({"archive_member": member_name, "locator_type": "archive_member", "locator": member_name})
                result.append(item)
        return result
    except (zipfile.BadZipFile, tarfile.TarError, OSError) as exc:
        raise DocumentFormatError(f"Unable to parse archive: {exc}") from exc


def _ics_document(data: bytes | str, source_url: str) -> list[DocumentObservation]:
    content = _read_text(data, "utf-8").replace("\r\n ", "").replace("\n ", "")
    result = []
    for index, block in enumerate(re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", content, re.S), start=1):
        fields = {}
        for line in block.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                fields[key.split(";", 1)[0].upper()] = value.strip()
        title = fields.get("SUMMARY") or f"Calendar event {index}"
        summary = " — ".join(value for value in (fields.get("DESCRIPTION"), fields.get("LOCATION")) if value)
        result.append(_observation(title, f"{source_url}#event={index}", summary, published_at=fields.get("DTSTART"), locator_metadata={
            "document_type": "ics", "locator_type": "calendar_event", "locator": f"VEVENT {index}", "event_index": index,
        }))
    return result


def normalize_document(data: bytes | str, *, filename: str = "document.txt", source_url: str | None = None, kind: str = "auto") -> list[DocumentObservation]:
    """Normalize document bytes/text into FeedItem-compatible observations."""
    effective_url = _source_url(source_url, filename)
    normalized_kind = kind.casefold().lstrip(".")
    suffix = Path(filename).suffix.casefold().lstrip(".")
    if normalized_kind == "auto":
        normalized_kind = suffix or "txt"
    if normalized_kind in {"txt", "text", "md", "markdown"}:
        return _text_document(data, effective_url, kind="markdown" if normalized_kind in {"md", "markdown"} else "text", filename=filename)
    if normalized_kind in {"html", "htm"}:
        return _html_document(data, effective_url, filename)
    if normalized_kind == "csv":
        return _csv_document(data, effective_url)
    if normalized_kind in {"json", "geojson"}:
        return _json_document(data, effective_url)
    binary = data.encode("utf-8") if isinstance(data, str) else data
    if normalized_kind == "pdf":
        return _pdf_document(binary, effective_url)
    if normalized_kind in {"docx", "doc"}:
        if normalized_kind == "doc":
            raise DocumentFormatError("Legacy .doc files are not supported; convert them to DOCX first")
        return _docx_document(binary, effective_url)
    if normalized_kind == "odt":
        return _odt_document(binary, effective_url)
    if normalized_kind in {"xlsx", "xlsm"}:
        return _xlsx_document(binary, effective_url)
    if normalized_kind in {"pptx"}:
        return _pptx_document(binary, effective_url)
    if normalized_kind in {"zip", "tar", "gz", "tgz", "bz2", "xz"}:
        return _archive_document(binary, effective_url, filename)
    if normalized_kind in {"ics", "ical", "calendar"}:
        return _ics_document(binary, effective_url)
    if normalized_kind in {"png", "jpg", "jpeg", "tif", "tiff", "webp", "bmp"}:
        return _ocr_document(binary, effective_url, filename)
    raise UnsupportedDocumentError(f"Unsupported document format: {normalized_kind}")


def parse_document(filename: str, payload: bytes | str) -> tuple[list[DocumentObservation], dict[str, Any]]:
    """Compatibility entry point for local-file ingestion.

    It keeps the parser independent from the local-file service while returning
    a small metadata record useful to callers that index imported files.
    """
    raw = payload.encode("utf-8") if isinstance(payload, str) else payload
    items = normalize_document(raw, filename=filename)
    return items, {
        "filename": filename,
        "document_type": Path(filename).suffix.casefold().lstrip("."),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "observation_count": len(items),
    }


def ingest_document(path: str | Path, *, source_url: str | None = None, kind: str = "auto") -> list[DocumentObservation]:
    """Read and normalize a local document, preserving useful locators."""
    document_path = Path(path)
    try:
        data = document_path.read_bytes()
    except OSError as exc:
        raise DocumentError(f"Unable to read document '{document_path}': {exc}") from exc
    return normalize_document(data, filename=document_path.name, source_url=source_url, kind=kind)
