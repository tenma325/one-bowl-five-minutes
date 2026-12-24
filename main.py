"""One Bowl, Five Minutes: Best High-Protein Snack.

This program assembles a single-line recipe for a snack bowl
that a hungry person can genuinely build in five minutes from
things already sitting in an ordinary kitchen: yogurt and
cottage cheese from the fridge door, a boiled egg, a small
tin of tuna, and whatever salad vegetables are still crisp.

The recipe is written to be eaten cold, straight from the
bowl, with no cooking beyond the egg that was boiled earlier
in the week. Its whole argument is that high protein does
not need a shopping trip, a blender, or a meal-prep Sunday.

Running this script writes that one recipe line, unchanged,
to /output/entry.txt, inside the 180 character ceiling.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Greek yogurt, cottage cheese, a chopped boiled egg, canned tuna, "
    "cherry tomatoes, cucumber, olive oil, lemon and chili flakes: "
    "fold, salt, eat cold in five minutes flat."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 180


def protein_sources() -> list:
    """List the four protein carriers doing the heavy lifting."""
    return ["greek yogurt", "cottage cheese", "boiled egg", "canned tuna"]


def build_recipe_line() -> str:
    """Assemble the recipe exactly as it will be judged."""
    line = (
        "Greek yogurt, cottage cheese, a chopped boiled egg, canned tuna, "
        "cherry tomatoes, cucumber, olive oil, lemon and chili flakes: "
        "fold, salt, eat cold in five minutes flat."
    )
    return line


def freshness_notes() -> str:
    """Record why the cold vegetables earn their place in the bowl."""
    return "tomato and cucumber keep a rich, salty bowl tasting awake"


def five_minute_audit(line: str) -> str:
    """Summarise the clock and character checks for this recipe."""
    return (
        f"recipe filed at {len(line)} characters; "
        "no hob, no oven, no waiting around required"
    )


def serving_vessel() -> str:
    """Name the only equipment this recipe ever asks for."""
    return "one bowl, one fork, and a tin opener that has seen things"


def pantry_assumption() -> str:
    """State the only shopping assumption the recipe makes."""
    return "every ingredient is the kind that already lives in a home kitchen"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, 180 characters at most."""
    assert "\n" not in line, "the recipe must stay on a single line"
    assert len(line) <= CHAR_LIMIT, f"too long: {len(line)} characters"
    assert len(protein_sources()) == 4


def main() -> None:
    recipe = build_recipe_line()
    assert recipe == ENTRY_TEXT
    check_line(recipe)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(recipe + "\n", encoding="utf-8")
    print(f"wrote {len(recipe)} characters to {OUTPUT_PATH}")
    print(five_minute_audit(recipe))


if __name__ == "__main__":
    main()
