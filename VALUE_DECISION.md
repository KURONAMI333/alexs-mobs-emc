# Value decisions — EMC for Alex's Mobs 0.1.0

The full value table and per-item reasons live in `tools/generate_emc.py` (`VALUES`).
This document records the sources, pricing bands, Capsid conversions, and explicit
exclusions used for the Forge 1.20.1 release.

## Sources

- Host release jar: `alexsmobs-1.22.9.jar` (Minecraft 1.20.1 Forge, CF 426558).
- Vanilla anchors and baseline behavior: `ProjectE-1.20.1-PE1.0.1.jar` (`defaults.json`).
- Automated jar survey: 292 total ids (`PRIM` 29, `AUTO` 19, `GEAR` 15, `SKIP` 33, `?` 196 including 89 spawn eggs).

Vanilla anchors used:
`cobblestone`/`stone` 1, `flint` 4, `slime_ball` 32, `egg` 32, `rotten_flesh` 32,
`brown_wool` 48, `bone_meal` 48, `feather` 48, `cod`/`beef` 64, `leather` 64,
`scute` 96, `bone` 144, `prismarine_shard` 256, `flint_and_steel` 260,
`ender_pearl` 1024, `#minecraft:music_discs` 2048, `ghast_tear` 4096.

## Rules

1. **Primitives and verified survival acquisitions (`values.before`, 70 items).**
   - **PRIM (27 of 29)**: World-gathered blocks, mob drops, and gameplay reward loot
     with no non-circular recipe.
     - `alexsmobs:music_disc_thime` is omitted because ProjectE already values
       `#minecraft:music_discs` at 2048 (leaving it out avoids a double definition).
     - `alexsmobs:cosmic_cod` is omitted from `values.before` and instead derived at 64
       from its Capsid conversion (`minecraft:cod` -> `alexsmobs:cosmic_cod`).
   - **Verified `?` items (43)**: Items classified `?` by recipe/loot-table scan whose
     survival acquisition is verified in global loot modifiers (`ancient_dart`,
     `banana`, `pigshoes`), mob loot tables (`bear_dust`, `blood_sac`,
     `bone_serpent_tooth`, `centipede_leg`, `cockroach_wing_fragment`,
     `crocodile_scute`, `dropbear_claw`, `elastic_tendon`, `emu_feather`,
     `farseer_arm`, `gazelle_horn`, `guster_eye`, `hemolymph_sac`, `kangaroo_hide`,
     `kangaroo_meat`, `lobster_tail`, `moose_ribs`, `mosquito_proboscis`,
     `raccoon_tail`, `rainbow_jelly`, `rattlesnake_rattle`, `raw_catfish`,
     `roadrunner_feather`, `rocky_shell`, `soul_heart`,
     `tarantula_hawk_wing_fragment`, `warped_muscle`), or Java-side world/mob
     interactions (`ambergris`, `cachalot_whale_tooth`, `emu_egg`, `gongylidia`,
     `komodo_spit`, `lava_bottle`, `lost_tentacle`, `mungal_spores`,
     `shed_snake_skin`, `shrimp_fried_rice`, `spiked_scute`, `stink_bottle`).

2. **Vanilla-lower-bound protection.**
   Several Alex's Mobs recipes produce vanilla items. Each seed is priced at or above
   the exact floor required so no vanilla item loses EMC:
   - `bison_fur_block` = 144 -> `bison_fur` = 16 -> `4 * 16 = 64 >= brown_wool (48)` (and `bison_carpet` = 96 integer).
   - `fish_bones` = 96 -> `2 * bone_meal (48) = 96`.
   - `dropbear_claw` = 256 -> `256 + flint (4) = 260 = flint_and_steel`.
   - `kangaroo_hide` = 32 -> `2 * 32 = 64 = leather`.
   - `komodo_spit` = 16 -> `3 * 16 = 48 >= slime_ball (32)`.

3. **Capsid transformations (`groups.alexsmobs_capsid`, 3 conversions).**
   From `data/alexsmobs/capsid_recipes/`:
   - `minecraft:cod` -> `alexsmobs:cosmic_cod` (64)
   - `alexsmobs:mosquito_larva` -> `alexsmobs:mysterious_worm` (144)
   - `alexsmobs:dimensional_carver` -> `alexsmobs:shattered_dimensional_carver` (139264)
   The fourth recipe (`music_disc_daze` from `#minecraft:music_discs`) is omitted because
   `#minecraft:music_discs` already prices `alexsmobs:music_disc_daze` at 2048.

4. **Derived by ProjectE (not hand-written).**
   - All `AUTO` (19) and crafted/smelted `?` items (such as `animal_dictionary`,
     `blood_sprayer`, `boiled_emu_egg`, `cockroach_wing`, cooked meats, locators,
     `hemolymph_blaster`, `mosquito_larva`, `rainbow_glass`, `sculk_boomer`,
     `stink_ray`, `tarantula_hawk_wing`, `transmutation_table`, `vine_lasso`) derive
     automatically from the seeded primitives.
   - `alexsmobs:poison_bottle` (93) and all Alex's Mobs brewed potions and tipped arrows
     derive via ProjectE's `BrewingMapper` from `AMEffectRegistry` brewing recipes.
   - `alexsmobs:tarantula_hawk_elytra` stays unvalued because `minecraft:elytra` has no
     baseline ProjectE EMC.

5. **Explicit exclusions (unvalued, 155 total ids).**
   - **Spawn eggs (89)**: `spawn_egg_*` have no survival EMC (verified 0 in server dump).
   - **Buckets and mob captures (18)**: 16 `*_bucket` items, `potted_flutter`, and `terrapin_egg`.
   - **Technical / renderer / unused items (22)**: `tab_icon`, `*_hand`, `*_inventory`,
     `dimensional_carver_shard_0..10` (11), `halo`, `insulated_with_fur`, and
     `warped_mixture` (no survival acquisition route).
   - **End-pirate / unfinished / spray technical blocks (16)**: `end_pirate_*`,
     `ender_residue`, `phantom_sail`, `purpur_planks*`, `red_sand_circle`,
     `sand_circle`, `skunk_spray`, `spectre_sail`.
   - **GEAR and non-craftable loot equipment**: `fedora`, `ghostly_pickaxe`,
     `novelty_hat`, `skelewag_sword`, `sombrero`, `unsettling_kimono` remain unvalued
     (stateful drop/reward gear). Craftable armour/gear (`centipede_leggings`,
     `crocodile_chestplate`, `emu_leggings`, `flying_fish_boots`, `frontier_cap`,
     `froststalker_helmet`, `moose_headgear`, `roadrunner_boots`, `rocky_chestplate`,
     `spiked_turtle_shell`) derives automatically from its ingredients via vanilla recipes.

## Checks run

- `python3 tools/generate_emc.py --check` -> `ok: 70 Forge ids, 3 Capsid conversions`.
- `emc_lint.py`: **A = 0**, B = 3 (the three 9:1 storage blocks `banana_slug_slime_block`,
  `bison_fur_block`, `straddlite_block`, each an exact 9x multiple of its base item).
- Dedicated Forge 1.20.1 server verification: see `_docs/VERIFY.md`.

## Audit notes (2026-12-21)

- `alexsmobs:lava_bottle` (`64` EMC) and `alexsmobs:stink_bottle` (`64` EMC): right-clicking lava with an empty glass bottle yields `lava_bottle` without consuming the lava source block (+63 EMC/click), comparable in rate to vanilla mooshroom stew (+64 EMC/click) and milk buckets. Accepted as documented.
