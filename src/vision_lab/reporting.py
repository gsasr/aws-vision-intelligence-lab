"""Geração de relatórios JSON para download."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from typing import Any


def build_report(kind: str, result: dict[str, Any]) -> bytes:
    report = {
        "project": "AWS Vision & Intelligence Lab",
        "schema_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "execution_mode": "local_offline",
        "service_simulation": False,
        "analysis": {"kind": kind, "result": result},
        "disclaimer": "Resultado gerado localmente. Nenhuma chamada AWS foi realizada.",
    }
    return json.dumps(report, ensure_ascii=False, indent=2).encode("utf-8")
