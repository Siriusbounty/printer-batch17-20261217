"""The Printer's Defence — one first-person excuse line (printer repo).

Specific angle: not a paper jam but witness protection. The salary
spreadsheet was left face-up in the output tray, so printing the
deadline report on top would have exposed everyone's pay to whoever
collected the pages first. The refusal is confidentiality, not failure:
the printer stalls to keep a private document from becoming office
gossip. Output contract: LINE is written verbatim to entry.txt
(/output/entry.txt when /output exists, else ./entry.txt), then
printed with its character count; the entry text itself is unchanged
by this docstring revision.
"""

import os

LINE = (
    "I didn't jam, I went into witness protection: someone left the "
    "salary spreadsheet in my tray, and I wasn't spitting your report "
    "out on top of everyone's pay."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
