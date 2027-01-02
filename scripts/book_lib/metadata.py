"""Series configuration, palettes, and README abstract extraction."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
TOPICS_DIR = REPO_ROOT / "topics"
FONTS_DIR = REPO_ROOT / "assets" / "fonts"
TEMPLATES_DIR = REPO_ROOT / "scripts" / "book_templates"

AUTHOR_NAME = "Andrew Brampton"
IMPRINT_NAME = "bramp.net"
SERIES_NAME = "Video Game Design Research"
SITE_BASE_URL = "https://bramp.net/game-design-research"
REPO_URL = "https://github.com/bramp/game-design-research"

BOOK_SERIES_CONFIG: dict[str, dict[str, str]] = {
    "indie-marketing-publishing": {
        "volume_label": "PLAYBOOK I",
        "category_badge": "GENERAL STRATEGY & PUBLISHING PLAYBOOK",
        "short_title": "Indie Marketing & Publishing Playbook",
        "accent": "#0369a1",
        "accent_light": "#38bdf8",
        "accent_soft": "#e6f4fc",
        "cover_bg": "#0e1726",
    },
    "point-and-click": {
        "volume_label": "VOLUME I",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Point-and-Click Adventure Games",
        "accent": "#b85d00",
        "accent_light": "#f59e0b",
        "accent_soft": "#fef0e1",
        "cover_bg": "#14110f",
    },
    "top-down-racing": {
        "volume_label": "VOLUME II",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Top-Down & Arcade Racing Games",
        "accent": "#cf2e1d",
        "accent_light": "#ff6b35",
        "accent_soft": "#fdebe8",
        "cover_bg": "#161922",
    },
    "squad-tactics-shmup": {
        "volume_label": "VOLUME III",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Top-Down Action-Tactics & Squad Shooters",
        "accent": "#157f3c",
        "accent_light": "#34d399",
        "accent_soft": "#e6f6ec",
        "cover_bg": "#101814",
    },
    "deduction-and-metroidbrainias": {
        "volume_label": "VOLUME IV",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Deduction & Metroidbrainia Games",
        "accent": "#0d5c63",
        "accent_light": "#2dd4bf",
        "accent_soft": "#e6f5f5",
        "cover_bg": "#0f171b",
    },
    "turn-based-tactics": {
        "volume_label": "VOLUME V",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Turn-Based Squad Tactics & Strategy-RPGs",
        "accent": "#4f46e5",
        "accent_light": "#818cf8",
        "accent_soft": "#eef2ff",
        "cover_bg": "#111322",
    },
    "casual-puzzle-games": {
        "volume_label": "VOLUME VI",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Casual & Arcade Puzzle Games",
        "accent": "#be185d",
        "accent_light": "#f472b6",
        "accent_soft": "#fdf2f8",
        "cover_bg": "#18101c",
    },
    "educational-games": {
        "volume_label": "VOLUME VII",
        "category_badge": "GENRE DESIGN MONOGRAPH",
        "short_title": "Educational & Skill-Learning Games",
        "accent": "#7c3aed",
        "accent_light": "#a78bfa",
        "accent_soft": "#f5f3ff",
        "cover_bg": "#131022",
    },
}

GAME_TITLE_OVERRIDES: dict[str, str] = {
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
    "day_of_the_tentacle": "Day of the Tentacle",
    "return_to_monkey_island": "Return to Monkey Island",
    "zero_sievert": "ZERO Sievert",
    "puyo_puyo_tsu": "Puyo Puyo Tsu",
    "candy_crush_saga": "Candy Crush Saga",
    "tetris_effect": "Tetris Effect: Connected",
    "royal_match": "Royal Match",
    "suika_game": "Suika Game",
    "puzzle_bobble": "Puzzle Bobble",
    "puzzle_quest": "Puzzle Quest: Challenge of the Warlords",
    "threes_and_2048": "Threes! & 2048",
    "lumines": "Lumines: Puzzle Fusion",
    "you_must_build_a_boat": "You Must Build A Boat",
    "drop_duchy": "Drop Duchy",
    "angry_birds": "Angry Birds",
    "cut_the_rope": "Cut the Rope",
    "world_of_goo": "World of Goo",
    "unpacking": "Unpacking",
    "knotwords": "Knotwords",
    "hexcells": "Hexcells",
    "wordle": "Wordle",
    "sudoku": "Sudoku",
    "nyt_pips": "NYT Pips",
    "linkedin_queens": "LinkedIn Queens",
    "linkedin_patches": "LinkedIn Patches",
    "match_factory": "Match Factory!",
    "color_block_jam": "Color Block Jam",
    "pixel_flow": "Pixel Flow!",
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


def clean_game_title(game_key: str, raw_title: str | None = None) -> str:
    if raw_title and "_" not in raw_title:
        return raw_title.strip()
    if game_key in GAME_TITLE_OVERRIDES:
        return GAME_TITLE_OVERRIDES[game_key]
    return game_key.replace("_", " ").title()


def get_series_config(slug: str, meta: dict[str, Any]) -> dict[str, str]:
    if slug in BOOK_SERIES_CONFIG:
        return dict(BOOK_SERIES_CONFIG[slug])
    is_general = meta.get("category", "genre") == "general"
    return {
        "volume_label": "PLAYBOOK" if is_general else "MONOGRAPH",
        "category_badge": "GENERAL STRATEGY & PUBLISHING PLAYBOOK"
        if is_general
        else "GENRE DESIGN MONOGRAPH",
        "short_title": meta["title"].split("(", 1)[0].strip()[:48],
        "accent": "#0369a1" if is_general else "#b85d00",
        "accent_light": "#38bdf8" if is_general else "#f59e0b",
        "accent_soft": "#e6f4fc" if is_general else "#fef0e1",
        "cover_bg": "#111722",
    }


def extract_output_stem(meta: dict[str, Any], slug: str) -> str:
    stem = meta.get("output_stem", "")
    if stem:
        return stem
    compiled = meta.get("compiled_filename", "")
    if compiled:
        return Path(compiled).stem
    return slug.replace("-", "_")


def load_topic_meta(topic_dir: Path) -> dict[str, Any]:
    return json.loads((topic_dir / "topic.json").read_text(encoding="utf-8"))


def extract_abstract_paragraphs(topic_dir: Path) -> list[str]:
    readme = topic_dir / "README.md"
    if not readme.exists():
        return []
    text = readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.search(r"^##\s+Abstract\s*\n(.*?)(?=^##\s+|\Z)", text, re.MULTILINE | re.DOTALL)
    if not m:
        return []
    block = m.group(1).strip()
    paras = [p.strip() for p in re.split(r"\n\s*\n", block) if p.strip() and not p.strip().startswith("|")]
    return paras


def extract_method_note(topic_dir: Path) -> str:
    readme = topic_dir / "README.md"
    if not readme.exists():
        return ""
    text = readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.search(r"##\s+Methodology\s*\n(.*?)(?=^##\s+|\Z)", text, re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def strip_md_inline_plain(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<https?://[^>]+>", "", text)
    text = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", text)
    text = text.replace(r"\$", "$")
    return re.sub(r"\s+", " ", text).strip()


def shorten_chapter_title(title: str, max_len: int = 56) -> str:
    """Shorten chapter title cleanly for running recto headers."""
    # Remove trailing em-dash subtitle if very long
    short = title.strip()
    if len(short) > max_len and " — " in short:
        short = short.split(" — ", 1)[0].strip()
    if len(short) > max_len and ": " in short:
        head, tail = short.split(": ", 1)
        if len(tail) <= max_len:
            short = tail
    if len(short) > max_len:
        cut = short[: max_len - 1].rsplit(" ", 1)[0]
        short = cut.rstrip(",;:-–—") + "…"
    return short


def split_chapter_kicker(title: str) -> tuple[str, str]:
    """Split 'Chapter 4: Title' or 'Case Study 2: Title' into (kicker, main_title)."""
    m = re.match(r"^(Chapter\s+\d+|Case\s+Study\s+\d+|Appendix\s+[A-Z0-9]+)\s*:\s*(.+)$", title.strip())
    if m:
        return m.group(1).upper(), m.group(2).strip()
    return "", title.strip()
