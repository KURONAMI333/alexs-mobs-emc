"""Generate the ProjectE custom-conversion JSON for Forge 1.20.1 (PE1.0.1).

Output:
    forge-1.20.1/src/data/alexs_mobs_emc/pe_custom_conversions/alexs_mobs_emc.json

Ids and recipes come from the Alex's Mobs 1.20.1 release jar
(alexsmobs-1.22.9.jar). Only primitives, mob/world drops, and non-derivable
inputs are written in values.before; everything crafted or smelted via vanilla
recipes is derived by ProjectE. Capsid transformations (data/alexsmobs/capsid_recipes/)
are transcribed as groups conversions at the sum of their ingredients.

Usage:
    python3 tools/generate_emc.py [--check]
"""

from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = ROOT.parent
MODID = "alexs_mobs_emc"
OUT_FORGE = ROOT / "forge-1.20.1" / "src" / "data" / MODID / "pe_custom_conversions" / f"{MODID}.json"
DEFAULT_HOST_JAR = (
    WORKSPACE_ROOT
    / "_work"
    / "emc-wave2-20261221"
    / "host-jars"
    / "alexs_mobs_1.20.1-forge_alexsmobs-1.22.9.jar"
)

# (suffix, emc, reason)
VALUES: list[tuple[str, int, str]] = [
    # PRIM (27 items; music_disc_thime is already 2048 via #minecraft:music_discs,
    # cosmic_cod is derived via Capsid conversion from minecraft:cod = 64).
    ("acacia_blossom", 16, "small flower band (16); acacia leaves drop"),
    ("banana_peel", 16, "plant residue band (16); half banana value"),
    ("banana_slug_slime_block", 288, "9x slime_ball (32) = 288; banana_slug_slime derives to 32"),
    ("bear_fur", 64, "leather/hide band (64)"),
    ("bison_fur_block", 144, "9x bison_fur (16) = 144; 4x bison_fur = 64 >= brown_wool (48)"),
    ("blobfish", 64, "vanilla fish band (64)"),
    ("caiman_egg", 32, "vanilla egg band (32)"),
    ("capsid", 1024, "ender pearl band (1024); enderiophage drop / capsid block"),
    ("cockroach_ootheca", 32, "vanilla egg band (32)"),
    ("crocodile_egg", 32, "vanilla egg band (32)"),
    ("crystalized_banana_slug_mucus", 64, "2x slime_ball band (64)"),
    ("fish_bones", 96, "2x bone_meal (48) = 96; matches bonemeal_from_fish_bones"),
    ("flying_fish", 64, "vanilla fish band (64)"),
    ("froststalker_horn", 128, "mob horn band (128); froststalker drop"),
    ("leafcutter_ant_chamber", 16, "soil/chamber block band (16)"),
    ("leafcutter_ant_pupa", 64, "colony pupa loot/drop band (64)"),
    ("leafcutter_anthill", 32, "anthill block band (32)"),
    ("maggot", 16, "small insect/bait band (16)"),
    ("mimicream", 2048, "rare transmutation/repair catalyst (2048)"),
    ("moose_antler", 128, "mob antler band (128)"),
    ("platypus_egg", 32, "vanilla egg band (32)"),
    ("serrated_shark_tooth", 256, "prismarine_shard band (256); frilled/seal reward"),
    ("shark_tooth", 128, "mob tooth band (128)"),
    ("straddlite_block", 4608, "9x straddlite (512) = 4608; exact integer 9-way split"),
    ("triops_eggs", 32, "vanilla egg band (32)"),
    ("void_worm_eye", 8192, "end boss drop band (8192); 2x ghast_tear"),
    ("void_worm_mandible", 8192, "end boss drop band (8192); 2x ghast_tear"),
    # '?' items with verified survival acquisition (mob drops, block interactions, loot modifiers, feeding/cooking).
    ("ambergris", 512, "beached cachalot whale rescue reward / trade item (512)"),
    ("ancient_dart", 64, "jungle temple loot modifier projectile (64)"),
    ("banana", 32, "jungle leaves loot modifier fruit (32)"),
    ("bear_dust", 32, "grizzly bear drop (32)"),
    ("blood_sac", 64, "crimson mosquito drop (64)"),
    ("bone_serpent_tooth", 256, "nether bone serpent drop (256)"),
    ("cachalot_whale_tooth", 256, "cachalot whale drop (256)"),
    ("centipede_leg", 128, "cave centipede drop (128)"),
    ("cockroach_wing_fragment", 16, "cockroach drop; 4x -> cockroach_wing (64)"),
    ("crocodile_scute", 128, "crocodile drop (128); above turtle scute (96)"),
    ("dropbear_claw", 256, "dropbear drop; flint_and_steel (260) - flint (4) = 256"),
    ("elastic_tendon", 256, "murmur drop (256)"),
    ("emu_egg", 48, "emu egg / trader elephant loot (48)"),
    ("emu_feather", 64, "emu drop; above vanilla feather (48)"),
    ("farseer_arm", 2048, "end farseer drop (2048); transmutation_table ingredient"),
    ("gazelle_horn", 64, "gazelle drop (64)"),
    ("gongylidia", 64, "leafcutter ant chamber fungus harvest (64)"),
    ("guster_eye", 256, "guster drop (256)"),
    ("hemolymph_sac", 1024, "warped mosco boss-tier drop (1024)"),
    ("kangaroo_hide", 32, "kangaroo drop; 2x -> leather (64)"),
    ("kangaroo_meat", 64, "raw beef band (64)"),
    ("komodo_spit", 16, "komodo dragon secretion; 3x = 48 >= slime_ball (32)"),
    ("lava_bottle", 64, "glass bottle lava interaction (64)"),
    ("lobster_tail", 64, "raw meat/fish band (64)"),
    ("lost_tentacle", 1024, "giant squid vs cachalot whale drop (1024)"),
    ("moose_ribs", 64, "raw beef band (64)"),
    ("mosquito_proboscis", 128, "crimson mosquito drop (128)"),
    ("mungal_spores", 32, "mungus egg-cycle spore drop (32)"),
    ("pigshoes", 512, "piglin bartering loot modifier reward (512)"),
    ("raccoon_tail", 64, "raccoon drop (64)"),
    ("rainbow_jelly", 128, "comb jelly drop (128)"),
    ("rattlesnake_rattle", 128, "rattlesnake drop (128)"),
    ("raw_catfish", 64, "vanilla fish band (64)"),
    ("roadrunner_feather", 64, "roadrunner drop; above vanilla feather (48)"),
    ("rocky_shell", 128, "rocky roller drop (128)"),
    ("shed_snake_skin", 64, "anaconda shed drop (64)"),
    ("shrimp_fried_rice", 128, "mantis shrimp cooked food (128)"),
    ("skreecher_soul", 512, "deep dark skreecher drop (512)"),
    ("soul_heart", 256, "soul vulture drop (256)"),
    ("spiked_scute", 192, "alligator snapping turtle shear drop (192); 2x scute (96)"),
    ("stink_bottle", 64, "skunk spray bottled with glass_bottle (64)"),
    ("tarantula_hawk_wing_fragment", 64, "tarantula hawk drop; 4x -> wing (256)"),
    ("warped_muscle", 512, "warped mosco drop (512)"),
]

GEAR = {
    "centipede_leggings", "crocodile_chestplate", "emu_leggings", "fedora",
    "flying_fish_boots", "frontier_cap", "froststalker_helmet", "ghostly_pickaxe",
    "moose_headgear", "roadrunner_boots", "rocky_chestplate", "skelewag_sword",
    "sombrero", "spiked_turtle_shell", "unsettling_kimono",
}

SKIP_IDS = {
    # Bucket / capture items
    "blobfish_bucket", "comb_jelly_bucket", "cosmic_cod_bucket",
    "devils_hole_pupfish_bucket", "flying_fish_bucket", "frilled_shark_bucket",
    "large_catfish_bucket", "lobster_bucket", "medium_catfish_bucket",
    "mimic_octopus_bucket", "mudskipper_bucket", "platypus_bucket",
    "potted_flutter", "small_catfish_bucket", "stradpole_bucket",
    "terrapin_bucket", "terrapin_egg", "triops_bucket",
    # Technical / non-survival / renderer / unused
    "falconry_glove_hand", "falconry_glove_inventory", "halo",
    "insulated_with_fur", "tab_icon", "vine_lasso_hand",
    "vine_lasso_inventory", "warped_mixture",
    *(f"dimensional_carver_shard_{i}" for i in range(11)),
    # End pirate / unfinished / decorative world tech
    "end_pirate_anchor", "end_pirate_anchor_winch", "end_pirate_door",
    "end_pirate_flag", "end_pirate_ship_wheel", "end_pirate_trapdoor",
    "ender_residue", "phantom_sail", "purpur_planks", "purpur_planks_slab",
    "purpur_planks_stairs", "purpur_planks_wall", "red_sand_circle",
    "sand_circle", "skunk_spray", "spectre_sail",
}

GROUP_NAME = "alexsmobs_capsid"
GROUP_COMMENT = (
    "Alex's Mobs Capsid transformation recipes transcribed at the sum of "
    "their ingredients. music_disc_daze is omitted because #minecraft:music_discs "
    "already values all members at 2048."
)


def load_capsid_conversions(jar_path: Path) -> list[dict]:
    convs: list[dict] = []
    with zipfile.ZipFile(jar_path) as z:
        for name in sorted(z.namelist()):
            if not (name.startswith("data/alexsmobs/capsid_recipes/") and name.endswith(".json")):
                continue
            data = json.loads(z.read(name))
            res = data["result"]
            out_id = res["item"]
            if out_id == "alexsmobs:music_disc_daze":
                continue
            ingredients: dict[str, int] = {}
            for ing in data.get("ingredients", []):
                key = ing.get("item") or (f"#{ing['tag']}" if "tag" in ing else None)
                if not key:
                    raise ValueError(f"Unsupported capsid ingredient in {name}: {ing}")
                ingredients[key] = ingredients.get(key, 0) + int(ing.get("count", 1))
            convs.append({
                "output": out_id,
                "count": int(res.get("count", 1)),
                "ingredients": ingredients,
            })
    return convs


def build_doc(convs: list[dict]) -> dict:
    return {
        "comment": (
            "EMC for Alex's Mobs (Forge 1.20.1, ProjectE PE1.0.1). "
            "Hand-set primitives and mob/world drops plus Capsid conversions; "
            "ProjectE derives crafted, smelted and brewed products automatically."
        ),
        "values": {
            "before": {f"alexsmobs:{s}": v for s, v, _ in VALUES},
        },
        "groups": {
            GROUP_NAME: {
                "comment": GROUP_COMMENT,
                "conversions": convs,
            }
        },
    }


def check(convs: list[dict]) -> list[str]:
    errors: list[str] = []
    names = [s for s, _, _ in VALUES]
    if len(names) != len(set(names)):
        errors.append("duplicate id in VALUES")
    for s, v, why in VALUES:
        if type(v) is not int or v <= 0:
            errors.append(f"{s}: value must be positive int")
        if not why:
            errors.append(f"{s}: missing reason")
        if s in GEAR:
            errors.append(f"{s}: GEAR id valued")
        if s in SKIP_IDS or s.startswith("spawn_egg_"):
            errors.append(f"{s}: SKIP id valued")
        if s in {"music_disc_thime", "music_disc_daze"}:
            errors.append(f"{s}: already valued via #minecraft:music_discs")
    seeds = {f"alexsmobs:{s}" for s, _, _ in VALUES}
    outs = {c["output"] for c in convs}
    overlap = seeds & outs
    if overlap:
        errors.append(f"seed also a conversion output: {sorted(overlap)}")
    return errors


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="validate only")
    ap.add_argument("--host-jar", type=Path, default=DEFAULT_HOST_JAR)
    args = ap.parse_args()

    if not args.host_jar.is_file():
        raise SystemExit(f"missing host jar: {args.host_jar}")

    convs = load_capsid_conversions(args.host_jar)
    errors = check(convs)
    if errors:
        raise SystemExit("\n".join(errors))

    if args.check:
        print(f"ok: {len(VALUES)} Forge ids, {len(convs)} Capsid conversions")
        return

    doc = build_doc(convs)
    OUT_FORGE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FORGE.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(VALUES)} ids + {len(convs)} conversions -> {OUT_FORGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
