import asyncio
from pathlib import Path

from src.copy_file import copy_file
from src.logger import Logger

logger = Logger()


async def read_folder(source_path: Path, output_path: Path) -> None:
    logger.info(f"Source: {source_path}")
    logger.info(f"Target: {output_path}")

    if not source_path.exists():
        logger.error(f"Source folder does not exist: {source_path}")
        return
    if not source_path.is_dir():
        logger.error(f"Source path is not a folder: {source_path}")
        return

    await asyncio.to_thread(output_path.mkdir, parents=True, exist_ok=True)
    await _read_folder_recursive(source_path, output_path)


async def _read_folder_recursive(
    current_dir: Path,
    output_root: Path,
) -> None:
    try:
        items = await asyncio.to_thread(lambda: list(current_dir.iterdir()))
    except OSError as exc:
        logger.error(f"Failed to read folder {current_dir}: {exc}")
        return

    tasks = []

    for item in items:
        if item.is_file():
            tasks.append(copy_file(item, output_root))
        elif item.is_dir():
            tasks.append(_read_folder_recursive(item, output_root))

    if tasks:
        await asyncio.gather(*tasks)
