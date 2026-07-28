"""Build a distributable .skill archive from the committed skill directory."""

from pathlib import Path
import sys
import zipfile


def build_package(source_dir: Path, output_file: Path) -> None:
    source_dir = Path(source_dir)
    output_file = Path(output_file)
    if not (source_dir / "SKILL.md").is_file():
        raise ValueError(f"Missing SKILL.md in {source_dir}")

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_file, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file_path in sorted(path for path in source_dir.rglob("*") if path.is_file()):
            archive.write(file_path, Path(source_dir.name) / file_path.relative_to(source_dir))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    target = root / "dist" / "moments-psych-observer.skill"
    build_package(root / "moments-psych-observer", target)
    print(target)
