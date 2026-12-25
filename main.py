"""2026 life-review entry for make.fun.

The review line lives in entry.txt next to this script. Before
anything is written out, the line is checked as UTF-8, kept to a
single line, and held under the 200-character gate. The result
goes to /output/entry.txt in the sealed run, or to a local
output/ directory when testing on a laptop.
"""

from pathlib import Path

GATE_LIMIT = 200
ROOT = Path(__file__).resolve().parent


def read_review() -> str:
    text = (ROOT / "entry.txt").read_bytes().decode("utf-8")
    review = text.strip()
    if not review:
        raise SystemExit("entry.txt holds no review")
    if len(review.splitlines()) != 1:
        raise SystemExit("a one-line review must stay on one line")
    if len(review) > GATE_LIMIT:
        raise SystemExit(f"{len(review)} chars breaks the {GATE_LIMIT} gate")
    if "  " in review:
        raise SystemExit("review contains a double space")
    # A critic's verdict needs its rating up front and one turn:
    # the colon after the stars, then a single closing sentence.
    if ":" not in review[:20]:
        raise SystemExit("review should open with its star rating")
    if review.count(".") != 1 or not review.endswith("."):
        raise SystemExit("review must land as exactly one sentence")
    rating = review.split(":", 1)[0].strip().lower()
    if rating not in {"one star", "two stars", "three stars", "four stars", "five stars"}:
        raise SystemExit(f"unrecognised star rating: {rating!r}")
    words = review.split()
    if not 8 <= len(words) <= 32:
        raise SystemExit(f"review is {len(words)} words, keep it a one-liner (8-32)")
    if not review.isprintable():
        raise SystemExit("review contains non-printable characters")
    return review


def destination() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    folder = ROOT / "output"
    folder.mkdir(exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    review = read_review()
    target = destination()
    target.write_text(review + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != review:
        raise SystemExit("written review differs from entry.txt")
    print(f"review filed: {len(review)} characters")
    print(review)


if __name__ == "__main__":
    main()
