"""Game screenshot assignment and showcase filmstrip resolution for each topic."""

from __future__ import annotations

import json
from pathlib import Path

from .markdown import CAPTION_ONLY_RE, IMG_ONLY_RE, strip_md_to_plain

GAME_TITLE_OVERRIDES = {
    "gran_trak_10": "Gran Trak 10",
    "rc_pro_am": "R.C. Pro-Am",
    "super_off_road": "Super Off Road",
    "super_cars_ii": "Super Cars II",
    "micro_machines_1": "Micro Machines",
    "super_mario_kart": "Super Mario Kart",
    "rock_n_roll_racing": "Rock n' Roll Racing",
    "skidmarks": "Skidmarks",
    "micro_machines_v3": "Micro Machines V3",
    "motorstorm_rc": "MotorStorm RC",
    "generally": "GeneRally",
    "ikari_warriors": "Ikari Warriors",
    "gain_ground": "Gain Ground",
    "oregon_trail": "The Oregon Trail",
    "rockys_boots": "Rocky's Boots",
    "robot_odyssey": "Robot Odyssey",
    "math_blaster": "Math Blaster!",
    "number_munchers": "Number Munchers",
    "carmen_sandiego": "Carmen Sandiego",
    "simcity": "SimCity",
    "incredible_machine": "The Incredible Machine",
    "freddi_fish": "Freddi Fish",
    "zoombinis": "Zoombinis",
    "mavis_beacon": "Mavis Beacon Teaches Typing",
    "typing_of_the_dead": "The Typing of the Dead",
    "brain_age": "Brain Age",
    "minecraft_education": "Minecraft Education",
    "kerbal_space_program": "Kerbal Space Program",
    "dragonbox_algebra": "DragonBox Algebra",
    "rocksmith_2014": "Rocksmith 2014",
    "human_resource_machine": "Human Resource Machine",
    "seven_billion_humans": "7 Billion Humans",
    "discovery_tour": "Assassin's Creed Discovery Tour",
    "duolingo": "Duolingo",
    "prodigy_math": "Prodigy Math",
    "kahoot": "Kahoot!",
    "blooket": "Blooket",
    "turing_complete": "Turing Complete",
    "endless_alphabet": "Endless Alphabet",
    "pok_pok": "Pok Pok Playroom",
}

SHOWCASE_DEFAULTS = {
    "point-and-click": [
        "foolish_mortals_01.jpg",
        "disco_elysium_01.jpg",
        "return_to_monkey_island_01.jpg",
        "day_of_the_tentacle_01.jpg",
    ],
    "top-down-racing": [
        "art_of_rally_01.jpg",
        "circuit_superstars_01.jpg",
        "make_way_01.jpg",
        "super_woden_gp_2_01.jpg",
    ],
    "squad-tactics-shmup": [
        "door_kickers_2_01.jpg",
        "shadow_tactics_01.jpg",
        "aliens_dark_descent_01.jpg",
        "helldivers_1_01.jpg",
    ],
    "indie-marketing-publishing": [
        "balatro_01.jpg",
        "dredge_01.jpg",
        "animal_well_01.jpg",
        "manor_lords_01.jpg",
    ],
    "deduction-and-metroidbrainias": [
        "case_golden_idol_01.jpg",
        "blue_prince_01.jpg",
        "chants_of_sennaar_01.jpg",
        "ace_attorney_01.jpg",
    ],
    "turn-based-tactics": [
        "tactical_breach_wizards_01.jpg",
        "into_the_breach_01.jpg",
        "battle_brothers_01.jpg",
        "xcom_2_01.jpg",
    ],
    "educational-games": [
        "oregon_trail_01.jpg",
        "kerbal_space_program_01.jpg",
        "turing_complete_01.jpg",
        "zoombinis_01.jpg",
    ],
}


def clean_game_title(game_key: str, raw_title: str | None) -> str:
    if raw_title and "_" not in raw_title:
        return raw_title.strip()
    if game_key in GAME_TITLE_OVERRIDES:
        return GAME_TITLE_OVERRIDES[game_key]
    return game_key.replace("_", " ").title()


def resolve_topic_media(td: Path, meta: dict) -> tuple[dict[str, dict], list[dict]]:
    """Assign a unique gameplay hero screenshot to every chapter and pick 4 topic showcase frames."""
    shots_dir = td / "screenshots"
    manifest_path = td / "screenshots_manifest.json"
    manifest: dict = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    all_shots: list[str] = []
    file_to_gkey: dict[str, str] = {}
    file_to_game: dict[str, str] = {}
    seen_shots: set[str] = set()
    for gk, gv in manifest.items():
        if not isinstance(gv, dict):
            continue
        gtitle = clean_game_title(gk, gv.get("title"))
        for im in gv.get("images", []):
            fn = im.get("filename", "")
            if fn and fn not in seen_shots and (shots_dir / fn).exists():
                all_shots.append(fn)
                seen_shots.add(fn)
                file_to_gkey[fn] = gk
                file_to_game[fn] = gtitle

    # Include any unlisted local image files as a safe fallback
    if shots_dir.exists():
        for fp in sorted(shots_dir.iterdir()):
            if fp.is_file() and fp.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"} and fp.name not in seen_shots:
                gk = fp.stem.rsplit("_", 1)[0]
                all_shots.append(fp.name)
                seen_shots.add(fp.name)
                file_to_gkey[fp.name] = gk
                file_to_game[fp.name] = clean_game_title(gk, None)

    ordered: list[tuple[str, dict]] = [
        (part["title"], ch) for part in meta.get("parts", []) for ch in part.get("chapters", [])
    ]

    # Harvest verified alt text and captions from chapter Markdown files
    known_meta: dict[str, tuple[str, str]] = {}
    chapter_inline: dict[str, list[str]] = {}
    chapter_texts: dict[str, str] = {}
    for _, ch in ordered:
        ch_file = ch["file"]
        src_md = td / "chapters" / ch_file
        raw = src_md.read_text(encoding="utf-8").replace("\r\n", "\n")
        chapter_texts[ch_file] = raw
        lines = raw.splitlines()
        inline_shots: list[str] = []
        for idx, ln in enumerate(lines):
            m = IMG_ONLY_RE.match(ln.strip())
            if not m or "screenshots/" not in m.group(2):
                continue
            alt, src = m.group(1).strip(), m.group(2).strip()
            fn = Path(src.split("#", 1)[0]).name
            if not (shots_dir / fn).exists():
                continue
            inline_shots.append(fn)
            cap_plain = ""
            j = idx + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                mc = CAPTION_ONLY_RE.match(lines[j].strip())
                if mc:
                    cap_plain = strip_md_to_plain(mc.group(1))
            if fn not in known_meta or (cap_plain and not known_meta[fn][1]):
                known_meta[fn] = (alt, cap_plain)
        chapter_inline[ch_file] = inline_shots

    assigned_file: dict[str, str] = {}
    used_files: set[str] = set()
    shot_order = {fn: i for i, fn in enumerate(all_shots)}

    # Pass 0: explicit topic.json override
    for _, ch in ordered:
        ch_file = ch["file"]
        override = ch.get("hero_image")
        if override and (shots_dir / override).exists():
            assigned_file[ch_file] = override
            used_files.add(override)

    # Pass 1a: chapters whose inline screenshots all belong to a single game (e.g., Case Studies)
    for _, ch in ordered:
        ch_file = ch["file"]
        if ch_file in assigned_file:
            continue
        own = chapter_inline.get(ch_file, [])
        if not own:
            continue
        gkeys = {file_to_gkey.get(s, s) for s in own}
        if len(gkeys) == 1:
            cands = sorted(
                enumerate(own),
                key=lambda item: (item[1] in used_files, "_yt_" in item[1], item[0]),
            )
            pick = cands[0][1]
            assigned_file[ch_file] = pick
            used_files.add(pick)

    # Pass 1b: remaining chapters with inline screenshots (multi-game surveys/history)
    for _, ch in ordered:
        ch_file = ch["file"]
        if ch_file in assigned_file:
            continue
        own = chapter_inline.get(ch_file, [])
        if not own:
            continue
        cands = sorted(
            enumerate(own),
            key=lambda item: (item[1] in used_files, "_yt_" in item[1], item[0]),
        )
        pick = cands[0][1]
        assigned_file[ch_file] = pick
        used_files.add(pick)

    # Pass 2: cross-cutting chapters without inline screenshots
    for part in meta.get("parts", []):
        part_used_games = {
            file_to_gkey.get(assigned_file[c["file"]], "")
            for c in part.get("chapters", [])
            if c["file"] in assigned_file
        }
        for ch in part.get("chapters", []):
            ch_file = ch["file"]
            if ch_file in assigned_file:
                continue
            low = chapter_texts[ch_file].lower()
            best_shot = ""
            best_key = (-10**9, 0)
            for s in all_shots:
                gk = file_to_gkey.get(s, "")
                gtitle = file_to_game.get(s, "")
                short = gtitle.split(":")[0].split("(")[0].strip()
                mentions = low.count(gtitle.lower()) if gtitle else 0
                if len(short) >= 4 and short.lower() != gtitle.lower():
                    mentions += low.count(short.lower())
                score = (
                    (10000 if s not in used_files else 0)
                    + (2000 if "_yt_" not in s else 0)
                    + (400 if gk not in part_used_games else 0)
                    + min(mentions, 25) * 60
                    + (80 if s in known_meta else 0)
                )
                key = (score, -shot_order[s])
                if key > best_key:
                    best_key = key
                    best_shot = s
            if best_shot:
                assigned_file[ch_file] = best_shot
                used_files.add(best_shot)
                part_used_games.add(file_to_gkey.get(best_shot, ""))

    def _shot_entry(fn: str) -> dict:
        gtitle = file_to_game.get(fn, clean_game_title(Path(fn).stem, None))
        alt, cap = known_meta.get(fn, ("", ""))
        resolved_alt = alt if alt else f"{gtitle} gameplay screenshot"
        resolved_cap = cap if cap else (alt if alt else f"Featured frame from {gtitle}.")
        return {
            "filename": fn,
            "game": gtitle,
            "alt": resolved_alt,
            "caption": resolved_cap,
        }

    chapter_heroes = {ch_file: _shot_entry(fn) for ch_file, fn in assigned_file.items()}

    # Build 4-image showcase filmstrip for book landing page and catalog card
    slug = meta.get("slug", td.name)
    preferred = list(meta.get("hero_images") or SHOWCASE_DEFAULTS.get(slug, []))
    showcase_files: list[str] = []
    showcase_games: set[str] = set()
    for fn in preferred:
        if fn in seen_shots and fn not in showcase_files:
            showcase_files.append(fn)
            showcase_games.add(file_to_gkey.get(fn, fn))
            if len(showcase_files) >= 4:
                break

    if len(showcase_files) < 4:
        clean_pool = [s for s in all_shots if "_yt_" not in s and s not in showcase_files]
        fallback_pool = clean_pool or [s for s in all_shots if s not in showcase_files]
        distinct_cands = [s for s in fallback_pool if file_to_gkey.get(s, s) not in showcase_games]
        need = 4 - len(showcase_files)
        if len(distinct_cands) >= need:
            step = len(distinct_cands) / need
            for k in range(need):
                pick = distinct_cands[int(k * step)]
                showcase_files.append(pick)
                showcase_games.add(file_to_gkey.get(pick, pick))
        else:
            for s in fallback_pool:
                if s not in showcase_files:
                    showcase_files.append(s)
                    if len(showcase_files) >= 4:
                        break

    showcase_shots = [_shot_entry(fn) for fn in showcase_files[:4]]
    return chapter_heroes, showcase_shots
