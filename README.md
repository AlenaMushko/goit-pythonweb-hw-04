# Asynchronous File Sorter

This project recursively reads files from a source directory and asynchronously copies them to a target directory, grouping files by their extension.

## Technical Requirements Implemented

- Imports and uses asynchronous Python tools (`asyncio` and `asyncio.to_thread`).
- Uses `argparse.ArgumentParser` for command-line argument processing.
- Accepts required source and target directory arguments.
- Initializes source and target paths as `pathlib.Path` objects.
- Implements asynchronous recursive folder traversal in `read_folder`.
- Implements asynchronous file copying in `copy_file`.
- Distributes files into target subfolders based on extension:
  - `.jpg` -> `target/jpg/`
  - `.mp3` -> `target/mp3/`
  - files without extension -> `target/no_extension/`
- Logs all read/copy errors via a centralized logger.
- Starts the asynchronous `read_folder` flow from the main entry point.

## Installation

```bash
poetry install
```

## Usage

```bash
poetry run python main.py <SOURCE_FOLDER> <TARGET_FOLDER>
```

Example:

```bash
poetry run python main.py ./src/source_folder ./src/target
```
