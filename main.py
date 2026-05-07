import argparse
import sys
from config import get_base_url, ENTITIES
from fetcher import fetch_entity
from logger import get_logger
from writer import write_csv


def parse_args():
    parser = argparse.ArgumentParser(description="Backup IMT OData entities to CSV files.")
    parser.add_argument(
        "--landscape",
        required=True,
        choices=["dev", "test", "prod"],
        help="Target landscape to back up",
    )
    parser.add_argument(
        "--entities",
        nargs="+",
        default=ENTITIES,
        metavar="ENTITY",
        help=f"Entities to fetch (default: all). Available: {', '.join(ENTITIES)}",
    )
    parser.add_argument(
        "--output-dir",
        default="backups",
        help="Root folder for CSV output (default: backups/)",
    )
    parser.add_argument(
        "--log-dir",
        default="logs",
        help="Root folder for log files (default: logs/)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    log = get_logger(args.landscape, args.log_dir)

    try:
        base_url = get_base_url(args.landscape)
    except ValueError as e:
        log.error("%s", e)
        sys.exit(1)

    log.info("Landscape : %s", args.landscape)
    log.info("Base URL  : %s", base_url)
    log.info("Entities  : %s", ", ".join(args.entities))
    log.info("Output dir: %s", args.output_dir)

    failed = []
    for entity in args.entities:
        log.info("Fetching %s...", entity)
        try:
            records = fetch_entity(base_url, entity, log)
            write_csv(records, args.landscape, entity, args.output_dir, log)
        except Exception as e:
            log.error("Failed to process %s: %s", entity, e, exc_info=True)
            failed.append(entity)

    if failed:
        log.error("Run completed with errors. Failed entities: %s", ", ".join(failed))
        sys.exit(1)
    else:
        log.info("Run completed successfully.")


if __name__ == "__main__":
    main()
