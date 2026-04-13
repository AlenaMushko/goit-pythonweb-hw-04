import asyncio
import shutil
from pathlib import Path

from src.logger import Logger

logger = Logger()


async def copy_file(source_file: Path, destination_file: Path) -> None:
    try:
        extension = source_file.suffix.lower().lstrip(".") or "no_extension"
        target_dir = destination_file / extension
        target_file = target_dir / source_file.name

        await asyncio.to_thread(
            target_dir.mkdir,
            parents=True,
            exist_ok=True,
        )
        await asyncio.to_thread(shutil.copy2, source_file, target_file)

    except OSError as exc:
        logger.error(f"Failed to copy file {source_file} -> {target_file}: {exc}")
