"""Write the router's one-line excuse for the make.fun competition."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")

EXCUSE = "Per policy, the final 1% is reserved for suspense; your download has been placed in the express lane to nowhere, effective immediately."


def encode_entry(line: str) -> bytes:
    """Encode the judged line as UTF-8 with one trailing LF."""
    encoded = line.encode("utf-8")
    return encoded + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create the parent directory and replace any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Write the same excuse for every input."""
    content = encode_entry(EXCUSE)
    write_entry(ENTRY_PATH, content)


if __name__ == "__main__":
    main()
