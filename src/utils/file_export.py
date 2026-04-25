from datetime import datetime
from pathlib import Path
import re

from src.models.contracts import ApiFieldInspectionReport

OUTPUT_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "output"


def save_text_report(
    file_name_prefix: str,
    content: str,
    output_dir: Path | None = None,
) -> Path:
    target_dir = output_dir or OUTPUT_DIR
    target_dir.mkdir(parents=True, exist_ok=True)

    safe_prefix = _build_safe_file_name(file_name_prefix)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = target_dir / f"{safe_prefix}_{timestamp}.log"
    file_path.write_text(content, encoding="utf-8")
    return file_path


def export_api_field_report(
    report: ApiFieldInspectionReport,
    output_dir: Path | None = None,
) -> Path:
    content = _build_api_field_report_content(report)
    file_name_prefix = f"api_field_report_{report['endpoint'].replace('/', '_')}"
    return save_text_report(file_name_prefix, content, output_dir=output_dir)


def _build_api_field_report_content(report: ApiFieldInspectionReport) -> str:
    lines = [
        "PokeAPI field inspection report",
        f"Endpoint: {report['endpoint']}",
        f"Total top-level fields: {report['total_fields']}",
        "",
        f"Simple fields ({len(report['simple_fields'])}):",
    ]
    lines.extend(_format_field_lines(report["simple_fields"]))

    lines.append("")
    lines.append(f"List fields ({len(report['list_fields'])}):")
    lines.extend(_format_field_lines(report["list_fields"]))

    lines.append("")
    lines.append(f"Dict fields ({len(report['dict_fields'])}):")
    lines.extend(_format_field_lines(report["dict_fields"]))

    if report.get("other_fields"):
        lines.append("")
        lines.append(f"Other fields ({len(report['other_fields'])}):")
        lines.extend(_format_field_lines(report["other_fields"]))

    return "\n".join(lines) + "\n"


def _format_field_lines(fields: list[str]) -> list[str]:
    if not fields:
        return ["- none"]

    return [f"- {field}" for field in fields]


def _build_safe_file_name(value: str) -> str:
    normalized_value = re.sub(r"[^a-zA-Z0-9_-]+", "_", value).strip("_")
    return normalized_value or "report"
