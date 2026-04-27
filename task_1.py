import argparse
import shutil
from pathlib import Path


def copy_files_recursive(source_dir: Path, output_dir: Path) -> None:
    try:
        for item in source_dir.iterdir():
            if item.is_dir():
                copy_files_recursive(item, output_dir)
            elif item.is_file():
                extension = item.suffix[1:].lower() if item.suffix else "no_extension"

                target_dir = output_dir / extension
                target_dir.mkdir(parents=True, exist_ok=True)

                target_file = target_dir / item.name
                shutil.copy2(item, target_file)

                print(f"Copied: {item} -> {target_file}")

    except PermissionError:
        print(f"Немає доступу до директорії або файлу: {source_dir}")
    except FileNotFoundError:
        print(f"Директорію не знайдено: {source_dir}")
    except Exception as error:
        print(f"Помилка під час обробки {source_dir}: {error}")


def main():
    parser = argparse.ArgumentParser(
        description="Recursive file copier and sorter by extension"
    )

    parser.add_argument(
        "source",
        type=str,
        help="Path to source directory"
    )

    parser.add_argument(
        "destination",
        type=str,
        nargs="?",
        default="dist",
        help="Path to destination directory. Default: dist"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)
    output_dir = Path(args.destination)

    if not source_dir.exists():
        print("Вихідна директорія не існує.")
        return

    if not source_dir.is_dir():
        print("Вказаний шлях не є директорією.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    copy_files_recursive(source_dir, output_dir)

    print("Копіювання завершено.")


if __name__ == "__main__":
    main()