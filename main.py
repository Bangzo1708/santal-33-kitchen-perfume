"""Beginner perfume recipe entry for the Santal 33 kitchen-table bounty.

The program writes one short, self-contained recipe to /output/entry.txt.
Only the Python standard library is used (in fact, no imports are needed).
"""

# Recipe text: a 100 g batch (84 g carrier + 16 g aromatics), inspired by
# the public Santal 33 notes. Sandalwood leads, iris is clearly present,
# and leather is kept as a small dry accent for beginner safety.
RECIPE = """Santal 33-Inspired Kitchen Perfume (100 g batch)
Weigh on a 0.01 g scale into a clean glass bottle:
Perfumer's alcohol 84.00 g; sandalwood oil 7.00 g; iris fragrance oil 2.60 g; cedarwood oil 2.40 g; ambroxan powder 1.50 g; papyrus fragrance oil 1.10 g; violet leaf oil 0.60 g; leather accord oil 0.50 g; cardamom oil 0.30 g. Total: 100.00 g.
Mix: dissolve ambroxan in the alcohol, swirling until clear. Add sandalwood, iris, cedar and papyrus, then violet, leather and cardamom. Cap, shake gently 30 seconds, and label with the date.
Macerate/cure: keep sealed in a cool, dark cupboard for 4 weeks, shaking briefly every 2-3 days. Rest 48 hours, then test on paper; sandalwood should lead, iris feel powdery, leather stay a dry accent.
Safety: patch test one drop inside the elbow and wait 24 hours; stop if redness, itching or burning occurs. Flammable: keep away from flames and never heat the bottle. Avoid eyes and broken skin. Check supplier IFRA/allergen limits; never exceed them.
"""


def main() -> None:
    """Write the recipe as UTF-8 text to the grader's output file."""
    # /output already exists in the grader; never create, remove, or
    # chmod that directory itself -- just write the file inside it.
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(RECIPE)


if __name__ == "__main__":
    main()
