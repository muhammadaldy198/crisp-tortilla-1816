from pathlib import Path

# Pantry rebuild two: peanut noodles are a saturated median cluster, so
# this card rescues the other midnight cupboard - crisps and eggs become
# a Spanish tortilla. Exact ratios, soak/flip timing, QC locks.
CARD = """CRISP-BAG TORTILLA (1 pan, 14 min, stale crisps rescued)
Have: 60g potato crisps (plain best; cheese/onion works, skip paprika), 3 eggs, 40g onion, 15ml olive oil, 2g smoked paprika, pepper. No salt: crisps carry it.
1. Whisk eggs, paprika, pepper. Crush crisps in the bag to thumbnail pieces, fold in, press under the egg. Soak 8 minutes: supple, not mush.
2. Soften onion in oil in a 20cm nonstick pan, 3 minutes, no colour. Add the crisp-egg mix, level it, lid on, lowest heat.
3. Cook 4 minutes: edges set, centre still trembling. Plate over pan, flip in one brave move, slide back, 2 minutes more. No flip nerve? Grill top 90 seconds.
4. Rest 2 minutes off heat. Wedges should be just-set and custardy inside, crisp at the edges.
QC: rubbery = heat too high or no rest. Soggy = soaked past 10 minutes; 8 is the lock. Bland = more paprika, never salt.
Pro tip: mayo with 5ml vinegar and chilli on the side turns snack leftovers into tapas."""


def main() -> None:
    if not 600 <= len(CARD) <= 950:
        raise ValueError(f"card length {len(CARD)} outside 600-950")
    if CARD != CARD.strip():
        raise ValueError("card must be trimmed")
    for anchor in ("Have:", "QC:", "Pro tip:"):
        if anchor not in CARD:
            raise ValueError(f"missing anchor {anchor}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
