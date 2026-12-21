# EMC for Alex's Mobs

ProjectE EMC values for Alex's Mobs materials, mob drops, foods and Capsid
transformations on Forge 1.20.1.

Requires ProjectE (1.0.1+) and Alex's Mobs (1.22.9+, with Citadel) on Forge 1.20.1.
Bugs and questions: comment on the CurseForge page, or DM [@kuronami333 on X](https://x.com/kuronami333).

- Value table and reasons: `tools/generate_emc.py`; rules and exclusions: `VALUE_DECISION.md`.
- Server verification log summary: `_docs/VERIFY.md`.
- Store text: `_docs/STORE_BODY_EN.md`, `_docs/STORE_SUMMARY_EN.txt`.

## What it does

- Sets `values.before` on 70 primitive/drop/gathered items and transcribes 3 Capsid
  conversions (`cosmic_cod`, `mysterious_worm`, `shattered_dimensional_carver`).
- ProjectE derives crafted gear, cooked foods, locators, `poison_bottle`, and
  Alex's Mobs brewed potions/arrows automatically (193 new EMC entries in total,
  covering 137 Alex's Mobs items and 60 potion/arrow variants).
- Leaves spawn eggs, buckets, technical/renderer items, and non-craftable loot
  gear unvalued, and preserves all baseline vanilla and host EMC values (0 lowered).

## Build

```bash
python3 tools/generate_emc.py
python3 tools/build_forge_jar.py    # forge-1.20.1/build/emc-for-alexs-mobs-0.1.0+forge-1.20.1.jar
```

## License

All Rights Reserved; free to include in any modpack. See `LICENSE`.
Alex's Mobs is made by Alexthe668, Carro1001, Paint_Ninja and contributors; ProjectE is made by sinkillerj and contributors.
