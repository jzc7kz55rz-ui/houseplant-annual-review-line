"""HR paperwork, filed by the fern in the corner.

Twelve months of evidence, one verdict, no promotion.
"""

import pathlib

REVIEW = (
    "Annual review: exceeds expectations at apologizing to a dying "
    "fern, needs improvement at watering before the apology. "
    "Promotion to 'plant person' denied."
)
APPRAISAL_CAP = 200


def entry_text() -> str:
    """Confirm the appraisal fits the form's single line."""
    verdict = REVIEW.strip()
    assert 1 <= len(verdict) <= APPRAISAL_CAP, "review exceeds the form"
    return verdict


def file_it() -> None:
    """Submit the appraisal to the output directory for scoring."""
    out = pathlib.Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        form = out / "entry.txt"
    except OSError:
        form = pathlib.Path("entry.txt")
    form.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    file_it()
