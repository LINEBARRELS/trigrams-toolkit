"""JSON values at the resource protocol boundary."""
from typing import Any

JsonObject = dict[str, Any]

ENTRY_KINDS = {"WORKBOOK.md": "workbook", "PRINCIPLE.md": "principle", "JUDGEMENT.md": "judgement"}
