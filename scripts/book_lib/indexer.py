"""Curated Back-of-Book Index vocabulary builder & matcher."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .markdown_ast import inline_to_plain
from .metadata import clean_game_title

STOP_WORDS_SINGLE = {
    "overview", "introduction", "references", "summary", "conclusion", "verdict",
    "methodology", "actual", "actuals", "estimate", "estimates", "illustrative",
    "appendix", "chapter", "part", "section", "table", "figure", "diagram",
    "notes", "note", "source", "sources", "pros", "cons", "strengths", "weaknesses",
    "criticism", "reception", "legacy", "impact", "analysis", "synthesis",
    "lesson", "lessons", "takeaway", "takeaways", "example", "examples", "model",
    "models", "tier", "tiers", "score", "scores", "scorecard", "total", "base",
    "high", "low", "mid", "medium", "good", "bad", "best", "worst", "new", "old",
    "year", "years", "month", "months", "day", "days", "week", "weeks", "time",
    "cost", "costs", "price", "prices", "budget", "revenue", "units", "sales",
    "game", "games", "player", "players", "team", "teams", "studio", "studios",
    "indie", "title", "titles", "design", "system", "systems", "mechanic",
    "mechanics", "engine", "engines", "platform", "platforms", "level", "levels",
    "map", "maps", "room", "rooms", "puzzle", "puzzles", "story", "narrative",
    "art", "audio", "music", "sound", "ui", "ux", "core", "loop", "loops",
    "mode", "modes", "run", "runs", "era", "phase", "step", "steps", "rule",
    "rules", "type", "types", "key", "keys", "risk", "risks", "roi", "kpi",
    "data", "test", "playtest", "demo", "launch", "release", "review", "reviews",
    "genre", "subgenre", "market", "channel", "channels", "funnel", "metric",
    "metrics", "benchmark", "benchmarks", "case", "study", "profile", "profiles",
    "roadmap", "pipeline", "checklist", "rubric", "matrix", "blueprint",
    "bibliography", "master", "executive", "commercial", "strategy", "strategic",
    "critical", "historical", "evolution", "taxonomy", "craft", "modern",
    "classic", "early", "late", "first", "second", "third", "final", "primary",
    "secondary", "default", "custom", "manual", "auto", "bonus", "combo",
    "camera", "input", "control", "controls", "speed", "drift", "track", "tracks",
    "car", "cars", "squad", "enemy", "enemies", "weapon", "weapons", "damage",
    "cover", "line", "sight", "clue", "clues", "fact", "facts", "theory", "proof",
    "hint", "hints", "menu", "icon", "icons", "save", "load", "reset", "fail",
    "win", "loss", "none", "true", "false", "yes", "no", "both", "all", "other",
    "see", "also", "via", "per", "avg", "max", "min", "net", "gross", "usd",
    "pc", "console", "mobile", "web", "app", "api", "sdk", "dlc", "faq", "pdf",
    "positive", "negative", "mixed", "neutral", "balanced", "weighted", "raw",
    "median", "mean", "average", "range", "ratio", "rate", "share", "growth",
    "target", "floor", "ceiling", "cap", "gap", "hit", "miss", "pass",
    "action", "arcade", "racing", "mystery", "horror", "comedy", "drama",
    "stealth", "combat", "tactics", "shooter", "adventure", "replay", "value",
    "verdict", "why", "what", "how", "when", "where", "who",
    "walkthrough", "longplay", "postmortem", "interview", "developer",
    "publisher", "community", "marketing", "showcase", "convention",
    "funding", "contract", "pricing", "discount", "wishlist", "wishlists",
    "trailer", "capsule", "press", "creator", "streamer", "influencer",
    "localization", "porting", "merch", "licensing", "sequel", "remake",
    "remaster", "reboot", "spin-off", "expansion", "update", "patch",
    "conclusion", "references", "further reading", "citations",
    "question", "answer", "result", "results", "outcome", "outcomes",
    "option", "options", "tradeoff", "trade-offs", "pitfall", "pitfalls",
    "failure", "success", "constraint", "constraints", "advantage", "disadvantage",
    "overview & context", "background", "production", "development",
    "architecture", "engineering", "implementation", "tooling", "workflow",
    "pros / cons", "what works", "what fails", "why it works", "key finding",
    "key takeaway", "bottom line", "tl;dr", "recommendation", "recommendations",
    "adopt", "hard", "easy", "soft", "strong", "weak", "fast", "slow",
    "peak", "worst", "better", "worse", "modernize", "retire", "corpus",
    "friction", "lane", "re-read", "verify", "keep", "drop", "skip", "cut",
    "build", "ship", "wait", "stop", "start", "focus", "avoid", "prefer",
    "edna", "lane a", "lane b", "lane c", "tier s", "tier a", "tier b", "tier c",
}

GENERIC_PHRASE_RE = re.compile(
    r"^(?:"
    r"chapter\s+\d+|case\s+study\s+\d+|part\s+[ivx]+|era\s+\d+|section\s+\d+|"
    r"pillar\s+\d+|tier\s+[a-z0-9]|phase\s+\d+|step\s+\d+|profile\s+[a-z0-9]|"
    r"figure\s+\d+|table\s+\d+|lane\s+[a-z0-9]|p\d+[a-z]?|sub-\d+|note\s*\d+|"
    r"re-read\b|retire\b|peak brilliance|worst friction|"
    r"\d+|[\$\€\£\¥][\d.,]+|\d+%|https?://|www\."
    r")",
    re.IGNORECASE,
)

NOISY_CONTAINS_RE = re.compile(
    r"(?:actual|estimate|illustrative|calc\.|calculated|unverified|todo|"
    r"primary sources|references|bibliography|design lesson|what worked|"
    r"what failed|pros & cons|strengths &|weaknesses &|score breakdown|"
    r"critical reception|walkthrough|longplay|verified|disclosed|"
    r"vs\.|—|–|→|←|\$|http|www\.|`|\[|\]| / |\(\d{4}\))",
    re.IGNORECASE,
)


@dataclass
class IndexEntry:
    term: str
    sort_key: str
    primary_chapter: str | None = None
    priority: int = 1  # 3=case study/manifest, 2=compendium, 1=concept
    pattern: re.Pattern[str] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        esc = re.escape(self.term)
        left = r"(?<![A-Za-z0-9])" if self.term[0].isalnum() else ""
        right = r"(?![A-Za-z0-9])" if self.term[-1].isalnum() else ""
        # Case-sensitive for short acronyms (<=4 uppercase chars), insensitive otherwise
        flags = 0 if (len(self.term) <= 4 and self.term.isupper()) else re.IGNORECASE
        self.pattern = re.compile(f"{left}{esc}{right}", flags)


def _normalize_term(raw: str) -> str:
    t = raw.strip()
    # Strip trailing parenthetical year or annotation
    t = re.sub(r"\s*\([^)]*\)\s*$", "", t)
    t = re.sub(r"\s+", " ", t).strip(" .,:;-–—'\"/")
    # Title-case single lowercase words harvested from manifest keys (e.g., "mashed" -> "Mashed")
    if t and t == t.lower() and " " not in t and len(t) >= 4:
        t = t[0].upper() + t[1:]
    return t


def _is_valid_term(term: str, strict: bool = True) -> bool:
    if not term or len(term) < 3 or len(term) > 42:
        return False
    if GENERIC_PHRASE_RE.match(term):
        return False
    low = term.lower()
    if low in STOP_WORDS_SINGLE:
        return False
    if strict:
        if NOISY_CONTAINS_RE.search(term):
            return False
        # Must contain at least one letter and not be mostly digits/punctuation
        letters = sum(1 for c in term if c.isalpha())
        if letters < 3 or letters / len(term) < 0.6:
            return False
        words = term.split()
        if len(words) > 5:
            return False
        if all(w.lower() in STOP_WORDS_SINGLE for w in words):
            return False
        # Drop sentence fragments ending in verb/preposition artifacts or starting with lowercase
        if not (term[0].isupper() or term[0].isdigit()):
            return False
    return True


def _extract_case_study_subject(title: str) -> str | None:
    m = re.match(r"^Case\s+Study\s+\d+\s*:\s*(.+)$", title.strip())
    if not m:
        return None
    subj = m.group(1).strip()
    subj = re.sub(r"\s*\(\d{4}[^)]*\)\s*$", "", subj).strip()
    # Reject composite titles with multiple games separated by ", " or " & "
    # (individual titles are added via split below)
    if ", " in subj:
        return None
    if len(subj) > 44:
        return None
    return subj if _is_valid_term(subj, strict=False) else None


def _sort_key(term: str) -> str:
    k = term.lower().strip()
    for art in ("the ", "a ", "an "):
        if k.startswith(art) and len(k) > len(art) + 2:
            k = k[len(art) :]
            break
    return re.sub(r"[^a-z0-9]+", " ", k).strip()


def build_index_vocabulary(
    topic_dir: Path,
    meta: dict[str, Any],
    parsed_chapters: list[dict[str, Any]],
    max_terms: int = 300,
) -> list[IndexEntry]:
    """Build curated Back-of-Book Index entries (games, venues, engines, concepts)."""
    candidates: dict[str, tuple[str, int, str | None]] = {}  # low -> (display, priority, primary_ch)

    def add(raw: str, priority: int, primary_ch: str | None = None, strict: bool = True) -> None:
        term = _normalize_term(raw)
        if not _is_valid_term(term, strict=strict):
            return
        if " / " in term or re.search(r"\(\d{4}\)", term):
            return
        key = _sort_key(term)
        if not key or len(key) < 3:
            return
        existing = candidates.get(key)
        if existing is None or priority > existing[1]:
            candidates[key] = (term, priority, primary_ch or (existing[2] if existing else None))
        elif existing[2] is None and primary_ch:
            candidates[key] = (existing[0], existing[1], primary_ch)

    # Source 1: Screenshots manifest game titles (highest confidence)
    manifest_path = topic_dir / "screenshots_manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for gk, gv in manifest.items():
            if isinstance(gv, dict):
                gtitle = clean_game_title(gk, gv.get("title"))
                add(gtitle, priority=3, strict=False)

    # Source 2: Case Study subjects from topic.json (with primary_chapter!)
    for part in meta.get("parts", []):
        for ch in part.get("chapters", []):
            raw_t = ch["title"].strip()
            m_cs = re.match(r"^Case\s+Study\s+\d+\s*:\s*(.+)$", raw_t)
            if not m_cs:
                continue
            subj_full = re.sub(r"\s*\(\d{4}[^)]*\)\s*$", "", m_cs.group(1)).strip()
            # Split multi-game case study titles like "Gran Trak 10, Sprint 2 & Super Sprint"
            if ", " in subj_full or " & " in subj_full:
                parts_sub = re.split(r"\s*(?:,\s+|\s+&\s+)\s*", subj_full)
                # Keep whole title only if it's a single known game with "&" (e.g., "Edna & Harvey: The Breakout")
                if len(parts_sub) == 2 and ": " in parts_sub[1] and len(parts_sub[0].split()) == 1:
                    add(subj_full, priority=4, primary_ch=ch["file"], strict=False)
                elif len(parts_sub) == 2 and any(k in subj_full for k in ("1 & 2", "1 and 2")):
                    base = re.sub(r"\s+1\s*&\s*2$", "", subj_full).strip()
                    add(base, priority=4, primary_ch=ch["file"], strict=False)
                else:
                    for sub in parts_sub:
                        sub_clean = _normalize_term(sub)
                        if len(sub_clean) >= 4 and _is_valid_term(sub_clean, strict=True):
                            add(sub_clean, priority=4, primary_ch=ch["file"], strict=True)
            else:
                subj = _extract_case_study_subject(raw_t)
                if subj:
                    add(subj, priority=4, primary_ch=ch["file"], strict=False)

    # Source 3: Part II Critical Compendium table column 1/2 titles
    for ch in parsed_chapters:
        fname = ch["file"].lower()
        if "compendium" in fname or "survey" in fname or "03_" in fname:
            for b in ch["blocks"]:
                if b["type"] == "table" and b["ncols"] >= 4 and len(b["rows"]) >= 6:
                    hdr_texts = [inline_to_plain(h).lower().strip() for h in b["headers"]]
                    title_col = -1
                    for idx, ht in enumerate(hdr_texts[:3]):
                        if any(k in ht for k in ("game", "title", "campaign", "venue", "event", "name")):
                            title_col = idx
                            break
                    if title_col >= 0:
                        for row in b["rows"]:
                            cell_txt = inline_to_plain(row[title_col]).strip()
                            cell_txt = re.sub(r"^\d+[.)]\s*", "", cell_txt)
                            cell_txt = re.sub(r"\s*\(\d{4}[^)]*\).*$", "", cell_txt).strip()
                            if len(cell_txt) <= 40:
                                add(cell_txt, priority=2, primary_ch=ch["file"], strict=True)

    # Source 4: Recurring bold terms & domain concepts appearing across >= 3 distinct chapters
    term_chapters: dict[str, set[str]] = defaultdict(set)
    term_display: dict[str, Counter[str]] = defaultdict(Counter)

    def harvest_inlines(inlines: list[dict[str, Any]], ch_file: str) -> None:
        for n in inlines:
            if n["type"] == "bold":
                txt = _normalize_term(inline_to_plain(n["children"]))
                if _is_valid_term(txt, strict=True) and len(txt.split()) <= 3:
                    k = _sort_key(txt)
                    if k and len(k) >= 4:
                        term_chapters[k].add(ch_file)
                        term_display[k][txt] += 1
            elif n["type"] in ("italic", "link"):
                harvest_inlines(n["children"], ch_file)

    for ch in parsed_chapters:
        cf = ch["file"]
        for b in ch["blocks"]:
            if b["type"] == "paragraph":
                harvest_inlines(b["inlines"], cf)

    concept_ranked: list[tuple[int, str]] = []
    for k, chs in term_chapters.items():
        if k in candidates:
            continue
        if len(chs) >= 3:
            best_disp = term_display[k].most_common(1)[0][0]
            if re.search(r"\b(is|are|was|were|be|been|has|have|had|the|and|or|for|with|from|into)\b$", best_disp, re.I):
                continue
            if best_disp.lower().endswith(("ing", "ly")) and len(best_disp.split()) == 1:
                continue
            concept_ranked.append((len(chs), best_disp))
    concept_ranked.sort(key=lambda x: (-x[0], x[1].lower()))
    for _, disp in concept_ranked[:100]:
        add(disp, priority=1, strict=True)

    ranked = sorted(candidates.values(), key=lambda x: (-x[1], _sort_key(x[0])))
    chosen = ranked[:max_terms]
    entries = [IndexEntry(term=t, sort_key=_sort_key(t), primary_chapter=pc, priority=pr) for t, pr, pc in chosen]
    entries.sort(key=lambda e: (-len(e.term), e.sort_key))
    return entries


def find_index_hits(
    text: str,
    entries: list[IndexEntry],
    chapter_file: str,
    already_seen_in_section: set[str],
    is_heading: bool = False,
) -> list[tuple[str, bool]]:
    """Return list of (term, is_primary) matching text not yet tagged in this section."""
    if not text or len(text) < 3:
        return []
    hits: list[tuple[str, bool]] = []
    matched_spans: list[tuple[int, int]] = []
    for e in entries:
        if e.term in already_seen_in_section:
            continue
        m = e.pattern.search(text)
        if not m:
            continue
        span = m.span()
        # Avoid overlapping sub-matches (e.g., matching "Monkey Island" inside "Return to Monkey Island")
        if any(not (span[1] <= s[0] or span[0] >= s[1]) for s in matched_spans):
            continue
        matched_spans.append(span)
        already_seen_in_section.add(e.term)
        is_primary = (e.primary_chapter == chapter_file) and (is_heading or e.priority >= 3)
        hits.append((e.term, is_primary))
    return hits
