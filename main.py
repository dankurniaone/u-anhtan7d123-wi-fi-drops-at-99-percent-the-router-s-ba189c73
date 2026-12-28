import os
from pathlib import Path

LINE = "I stopped at 99%, Maya. Your ex's playlist stays at 99% until you delete that 'u up?'"

def output_folders():
    folders = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        folders.append(Path(env_dir))
    folders.extend([Path("/output"), Path("./output")])
    return folders

def write_entry():
    assert 1 <= len(LINE) <= 180
    targets = output_folders()
    for folder in targets:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            pass

if __name__ == "__main__":
    write_entry()
    print(LINE)
