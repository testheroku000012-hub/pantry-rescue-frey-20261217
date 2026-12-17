"""Midnight Sardine Sambal Fried Rice - recipe card entry.

Writes one plain-text recipe card to /output/entry.txt.
Standard library only, deterministic, no arguments, no network.
"""

import os

CARD = """Midnight Sardine Sambal Fried Rice
Serves 1. 8 min, 1 pan.

- 250 g cold leftover rice (1 1/2 cups)
- 125 g can sardines in sambal; fish/sauce apart
- 1 egg + pinch salt; 2 shallots, sliced
- 1 tbsp + 1 tsp oil; 1 tsp soy sauce
- 1/2 tsp sugar; 1 tsp lime juice

1. Rub 1 tsp oil into rice; break clumps by hand so grains
   fry separate, not soggy.
2. Medium-high, 1 tbsp oil: shallots 90 sec, till golden.
   Add sambal sauce; fry 2 min till darker, oil beading.
   This kills the tinny canned-fish taste. Do not skip.
3. Push sauce aside; scramble egg 30 sec, fold in.
4. Rice in: press flat 60 sec, toss; repeat twice (3 min)
   till dry, separate, lightly toasted.
5. Fish last, 45 sec to warm. Off heat: soy, sugar, lime.
   Taste before salting; can is salty.

Pro tip: sauce needs 2 hard minutes, fish only warming.
Together = fishy mush; apart = firm chunks, clean heat.
"""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
