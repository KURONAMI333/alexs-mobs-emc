# Verification — EMC for Alex's Mobs 0.1.0

## Environment

- Loader / MC: Forge 1.20.1 (47.4.0)
- Host mod: `alexsmobs-1.22.9.jar` + `citadel-2.6.3-1.20.1.jar`
- ProjectE: `ProjectE-1.20.1-PE1.0.1.jar` (`debugLogging = true`, `pregenerate = true`)
- Add-on JAR: `forge-1.20.1/build/emc-for-alexs-mobs-0.1.0+forge-1.20.1.jar`

## Headless server baseline vs add-on diff

1. **Baseline (ProjectE + Citadel + Alex's Mobs only)**:
   - `Registered 1372 EMC values.`
   - Baseline `alexsmobs:*` entries already valued: 4 (`music_disc_thime` 2048,
     `music_disc_daze` 2048, `chorus_on_a_stick` 228, `hummingbird_feeder` 577).
2. **With `emc-for-alexs-mobs-0.1.0+forge-1.20.1.jar` loaded**:
   - Log confirmed: `Considering file alexs_mobs_emc:pe_custom_conversions/alexs_mobs_emc.json, ID alexs_mobs_emc:alexs_mobs_emc`
   - `Registered 1565 EMC values.` (+193 entries after `reload` and cold boot)
   - `PECore` ERROR count: **0** (the 4 WARN lines are ProjectE's built-in vanilla nugget/disc_fragment/andesite messages; 0 Alex's Mobs exploit warnings).
3. **Full `pregenerated_emc.json` diff (baseline 1372 -> with add-on 1565)**:
   - Added: **193** (133 `alexsmobs:*` items + 60 `alexsmobs:*` potion / splash / lingering / tipped arrow variants)
   - Removed: **0**
   - Lowered: **0**
   - Raised: **0**
   - Valued `alexsmobs:*` total: **137**
   - Valued `alexsmobs:spawn_egg_*`: **0**

## Notable derived checks

- `alexsmobs:cosmic_cod`: 64 (derived from `minecraft:cod` via Capsid conversion)
- `alexsmobs:mysterious_worm`: 144 (derived from `alexsmobs:mosquito_larva` via Capsid conversion)
- `alexsmobs:shattered_dimensional_carver`: 139264 (derived from `alexsmobs:dimensional_carver` via Capsid conversion)
- `alexsmobs:poison_bottle`: 93 (derived via `BrewingMapper` without lowering any vanilla potion)
- `alexsmobs:bison_fur`: 16 (`bison_carpet` 96; `minecraft:brown_wool` unchanged at 48)
- `alexsmobs:fish_bones`: 96 (`minecraft:bone_meal` unchanged at 48)
- `alexsmobs:dropbear_claw`: 256 (`minecraft:flint_and_steel` unchanged at 260)
- `alexsmobs:kangaroo_hide`: 32 (`minecraft:leather` unchanged at 64)
- `alexsmobs:komodo_spit`: 16 (`minecraft:slime_ball` unchanged at 32)
