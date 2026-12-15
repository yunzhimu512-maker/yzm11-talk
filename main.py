"""Write the one-line reply to /output/entry.txt, with ./output/entry.txt as fallback.

Deterministic and network-free: the reply text is a constant and the only
thing written is the entry line itself, with no trailing newline.
"""

import os

ENTRY = "Absolutely — give me five minutes to panic privately and rehearse apologies for crimes I haven't committed yet."


def _write(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


def main() -> None:
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            _write(path)
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
