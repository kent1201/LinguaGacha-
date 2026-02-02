from pathlib import Path
from opencc import OpenCC

FILES = [
    Path("module/Localizer/LocalizerZH.py"),
]

def main() -> None:
    cc = OpenCC("s2t")
    for file in FILES:
        text = file.read_text(encoding="utf-8")
        converted = cc.convert(text)
        file.write_text(converted, encoding="utf-8")
        print(f"Converted -> {file}")

if __name__ == "__main__":
    main()
