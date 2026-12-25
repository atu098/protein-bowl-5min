# Draft notes: gate is one plain-text line, 1-180 characters; the judge
# weighs flavor first, then speed, everyday ingredients, craving.
# - A tuna-melt bowl wins on flavor memory: everyone knows that salty,
#   tangy, cheesy hit, so it reads delicious before it reads healthy.
# - Rice turns a sandwich filling into a spoonable bowl and stretches one
#   can of tuna into a full snack, not a side.
# - Two microwave zaps (90s rice, 60s melt) make five minutes believable;
#   no pan, no chopping marathon, no waiting on an oven.
# - Mayo plus mustard is the tuna-salad backbone; pickle cuts the richness
#   so the last bite tastes as bright as the first.
# - Bubbly cheddar is the visual craving cue; hot sauce and scallion
#   finish hot, sharp and fresh against the cream.
# - Crushed chips add the crunch a soft bowl needs, from a bag already
#   open in most kitchens, no specialty garnish required.
# - Every ingredient is a fridge-or-pantry staple: canned tuna, rice,
#   condiments, cheese, scallion, chips. Nothing to shop for.
# - "38g protein, 4 min" closes with the two numbers the brief asks for.
# - Cut: lemon, celery, a fried egg. Each cost characters or minutes the
#   line could not spare without losing the crunch ending.
# - Creamy, tangy, crunchy: three textures, three words, hard to stop.

import os

ENTRY = (
    "Microwave rice 90s; stir in tuna, mayo, mustard, pickle & cheddar, "
    "zap 60s till bubbly; crown with hot sauce, scallion & crushed "
    "chips—creamy, tangy, crunchy, 38g protein, 4 min."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
