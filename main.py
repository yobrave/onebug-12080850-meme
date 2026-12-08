import json
import os
import sys
from pathlib import Path


def read_line() -> tuple[str, int]:
    root = Path(__file__).resolve().parent
    text = (root / "entry.txt").read_text(encoding="utf-8").strip()
    return text, len(text)


def main() -> int:
    text, size = read_line()
    if size == 0:
        print("gate: empty line", file=sys.stderr)
        return 1
    if size > 160:
        print(f"gate: {size} chars over 160", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(json.dumps({"chars": size, "written": str(out / "entry.txt"), "state": "emitted"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
