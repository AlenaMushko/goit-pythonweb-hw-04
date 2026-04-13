import asyncio
from src.parse_args import parse_args
from src.read_folder import read_folder


async def main():
    args = parse_args()
    source_path = args.source
    output_path = args.output

    if source_path and output_path:
        await read_folder(source_path, output_path)


if __name__ == "__main__":
    asyncio.run(main())
