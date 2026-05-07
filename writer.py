import csv
import logging
import os
from datetime import date


def write_csv(
    records: list[dict],
    landscape: str,
    entity: str,
    output_dir: str = "backups",
    logger: logging.Logger = None,
) -> str:
    """Write records to a timestamped CSV and return the file path."""
    log = logger or logging.getLogger(__name__)

    if not records:
        log.warning("%s: no records returned, skipping CSV write", entity)
        return ""

    folder = os.path.join(output_dir, landscape)
    os.makedirs(folder, exist_ok=True)

    filename = f"{date.today().isoformat()}_{entity}.csv"
    filepath = os.path.join(folder, filename)

    # Strip OData metadata fields (keys starting with __)
    clean_records = [
        {k: v for k, v in row.items() if not k.startswith("__")}
        for row in records
    ]

    fieldnames = list(clean_records[0].keys())
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clean_records)

    log.info("%s: wrote %d rows -> %s", entity, len(clean_records), filepath)
    return filepath
