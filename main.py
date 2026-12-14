import pathlib

JOKE = (
    "My assistant schedules my naps, drafts my apologies, and just "
    "cancelled my meeting with myself for low attendance."
)


def write_entry() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
