import argparse
import sys
from pathlib import Path


class HelpfulArgumentParser(argparse.ArgumentParser):
    """Shows the full help (like -h) when there are not enough arguments or they are not correct."""

    def error(self, message: str) -> None:
        self.print_help(file=sys.stderr)
        sys.stderr.write(f"\n{self.prog}: error: {message}\n")
        self.exit(2)


def parse_args() -> argparse.Namespace:
    parser = HelpfulArgumentParser(
        description="Recursively reads files in the source folder and copies them to the target folder.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Example:\n" "  poetry run python main.py ./source_folder ./target_folder"
        ),
    )
    parser.add_argument(
        "source",
        type=Path,
        metavar="SOURCE",
        help="Path to the source folder (from which to read files).",
    )
    parser.add_argument(
        "output",
        type=Path,
        metavar="OUTPUT",
        help="Path to the target folder (to copy; subfolders by file extension).",
    )
    return parser.parse_args()
