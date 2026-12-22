# SPDX-License-Identifier: MIT
import os

# Warm Trail Extrait: a base-heavy 25% extrait, so the musk and
# vanilla trail outlasts the fruit opening.
# 25g of scent oils in 75g of perfumer's alcohol is 25% extrait.
RECIPE = (
    "Warm Trail Extrait, a J'adore-inspired kitchen perfume, 100g "
    "bottle, 6-8 hour wear: 25g scent oils in 75g perfumer's alcohol "
    "(25% extrait). Top: pear 2g, melon 1g, magnolia 1g, peach 1g, "
    "mandarin 1g, bergamot 1g. Heart: jasmine 2g, lily-of-the-valley "
    "1g, tuberose 1g, freesia 1g, rose 2g, orchid 1g, plum 1g, violet "
    "1g. Base: musk 2g, vanilla 2g, cedar 2g, blackberry 2g. Weigh "
    "base oils into a glass bottle, swirl in the heart, then add the "
    "top last keeping fruit bright. Pour in the alcohol slowly, cap, "
    "and shake 30 seconds. Seal cool and dark 35 days, shaking weekly; "
    "paper-test day 14 and 28, chill overnight and coffee-filter if "
    "cloudy. Pear opens over jasmine-rose, then plum-blackberry melts "
    "into a long warm musk-vanilla-cedar trail. Patch test a spray on "
    "your inner forearm, wait 24 hours, skip broken skin, wash off if "
    "it itches or reddens."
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
