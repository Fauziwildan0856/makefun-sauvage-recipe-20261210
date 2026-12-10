import os
import sys

ENTRY = """Sauvage at Home — Inspired-by EDP (15 ml, ~20%)

FORMULA (concentrate 3.7 ml): Calabrian bergamot oil 24 drops (1.2 ml) — citrus top. Sichuan pepper oil 6 drops (0.3 ml), lavender oil 12 drops (0.6 ml) and star anise oil 4 drops (0.2 ml) — peppered floral heart. Ambroxan crystals 0.5 g, dissolved in 1 ml warm alcohol, plus vanilla absolute 8 drops (0.4 ml) — amber base.

METHOD: In a 30 ml amber bottle, add base first (ambroxan solution, vanilla), then heart (lavender, star anise, pepper), then top (bergamot), swirling after each. Cap and macerate 48 hours, cool and dark. Add 11.3 ml perfumer's alcohol 96%, shake 30 seconds, rest 14 days, shaking daily. Chill 24 hours, filter if cloudy, rest 48 hours before wearing. Final: 15 ml at ~20%, EDP strength.

SAFETY: Patch test — dab on your inner arm, wait 24 hours. Alcohol is highly flammable: no flames, mix away from heat. Work in a ventilated room, wear gloves. Store upright, cool and dark, away from children; use within 12 months."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError("ENTRY must be 1-1000 characters, got %d" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
