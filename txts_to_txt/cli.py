from pathlib import Path

from .combiner import combine_txt_files
from .log import logger, setup_logging

EXIT_OK = 0
EXIT_FAILURE = 1
EXIT_PARTIAL = 2


def main() -> int:
    setup_logging()
    result = combine_txt_files(Path.cwd() / "input")
    if not result.succeeded:
        return EXIT_FAILURE
    if result.read_errors:
        logger.warning(
            "Completed with %d read error(s); exiting with status %d",
            result.read_errors,
            EXIT_PARTIAL,
        )
        return EXIT_PARTIAL
    return EXIT_OK
