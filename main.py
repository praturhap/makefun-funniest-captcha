"""Writes one CAPTCHA one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
import os

LINE = "Select all squares with a traffic light. Take your time; I do enjoy watching a suspected human decide whether the pole counts."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
