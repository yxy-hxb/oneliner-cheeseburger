from pathlib import Path


RECIPE = "Sear a thin 45 g beef patty, flip, melt a slice of American cheese on top and tuck it in a soft toasted bun with dill pickles, diced onion, ketchup and mustard."


if __name__ == "__main__":
    if not (
        2 <= len(RECIPE) <= 160
        and RECIPE.isprintable()
        and RECIPE[0].isupper()
        and RECIPE.endswith(".")
        and not any(mark in RECIPE[:-1] for mark in ".!?")
    ):
        raise ValueError("Expected one unquoted recipe sentence of at most 160 characters")

    destination = Path("/output/entry.txt")
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(RECIPE, encoding="utf-8")
