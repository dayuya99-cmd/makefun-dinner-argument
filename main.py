from pathlib import Path

ENTRY_TEXT = "Air fryer \"wings\" are just hot fan chicken; if the skin doesn't shatter like glass, you baked sadness and called it crispy."
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 180


def check_entry_text(text):
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"entry length {size} is outside {MIN_CHARS}-{MAX_CHARS}")
    if text.strip() != text:
        raise ValueError("entry must not have surrounding whitespace")
    return text


def table_ready_note(text):
    words = text.split()
    return f"{len(words)} words, seasoned and ready to argue"


def confirm_disk_payload(path, text):
    payload = path.read_bytes()
    wanted = text.encode("utf-8")
    if payload != wanted:
        raise RuntimeError("disk payload drifted from the entry text")
    return len(payload)


def main():
    line = check_entry_text(ENTRY_TEXT)
    note = table_ready_note(line)
    if "ready" not in note:
        raise RuntimeError("entry note lost its serving cue")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    confirm_disk_payload(OUTPUT_PATH, line)


if __name__ == "__main__":
    main()
