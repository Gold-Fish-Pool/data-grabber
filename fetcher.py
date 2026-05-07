import logging
import requests
from config import get_headers, PAGE_SIZE


def fetch_entity(base_url: str, entity: str, logger: logging.Logger = None) -> list[dict]:
    """Fetch all records for an entity using $top/$skip pagination."""
    log = logger or logging.getLogger(__name__)
    records = []
    skip = 0
    headers = get_headers()

    while True:
        url = f"{base_url}/{entity}?$top={PAGE_SIZE}&$skip={skip}&$format=json"
        log.debug("GET %s", url)

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        # OData v2 wraps results under d.results
        batch = data.get("d", {}).get("results", data.get("value", []))

        records.extend(batch)
        log.info("%s: fetched %d records so far (batch size %d)", entity, len(records), len(batch))

        if len(batch) < PAGE_SIZE:
            break
        skip += PAGE_SIZE

    return records
