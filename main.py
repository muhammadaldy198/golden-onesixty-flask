# SPDX-License-Identifier: MIT
import os

# Golden One-Sixty Decigram: 160g, 28.8g fragrance + 131.2g alcohol.
# Vanilla heaviest 4.8g, bergamot smallest 0.3g. Checkpoints 11.3/24.1/28.8.
RECIPE = (
    "Golden One-Sixty Decigram, a J'adore-inspired perfume for "
    "one 160g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 131.2g perfumer's "
    "alcohol, base first: vanilla 4.8g, musk 3.2g, cedar 2.0g, "
    "blackberry 1.3g; scale checkpoint 11.3g, reweigh if it "
    "misses. Heart next: jasmine 3.5g, rose 2.9g, "
    "lily-of-the-valley 1.7g, tuberose 1.2g, freesia 1.1g, plum "
    "1.0g, orchid 0.8g, violet 0.6g; checkpoint 24.1g. Top last: "
    "pear 1.3g, magnolia 1.0g, melon 0.9g, peach 0.8g, mandarin "
    "0.4g, bergamot 0.3g, smallest because it shouts; checkpoint "
    "28.8g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
