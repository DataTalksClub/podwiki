#!/usr/bin/env python3
"""Helpers for reading DataTalks.Club podcast and people source files."""

from __future__ import annotations

import os
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
# Podcast episodes are published in the DataTalksClub/content repo
# (``podcasts/sNN/eMM.yaml`` plus ``eMM-transcript.yaml``). People profiles
# still live only in the retired website repo.
# PODWIKI_PODCAST_SOURCE points every script at another checkout's podcasts/.
DEFAULT_PODCAST_SOURCE = Path(
    os.environ.get("PODWIKI_PODCAST_SOURCE") or ROOT.parent / "content" / "podcasts"
)
DEFAULT_PEOPLE_SOURCE = ROOT.parent / "datatalksclub.github.io" / "_people"


def clean_value(value: object) -> str:
    text = str(value or "").strip().strip('"').strip("'")
    return text.replace('\\"', '"').replace("\\'", "'")


def yaml_string(value: object) -> str:
    text = str(value or "").replace("\\", "\\\\").replace('"', '\\"')
    return f'"{text}"'


def yaml_list(values: object) -> str:
    if not isinstance(values, list) or not values:
        return "[]"
    return "[" + ", ".join(yaml_string(value) for value in values) + "]"


def split_frontmatter(raw: str) -> tuple[dict[str, object], str, str]:
    if raw.startswith("_\n---\n"):
        raw = raw[2:]
    if not raw.startswith("---\n"):
        return {}, raw, ""
    end = raw.find("\n---", 4)
    if end == -1:
        return {}, raw, ""

    frontmatter_text = raw[4:end].strip()
    lines = frontmatter_text.splitlines()
    body = raw[end + 4 :].lstrip()
    meta: dict[str, object] = {}
    current_key: str | None = None

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("- ") and current_key:
            if not isinstance(meta.get(current_key), list):
                meta[current_key] = []
            meta[current_key].append(clean_value(stripped[2:]))
            continue
        if line.startswith(" ") and current_key:
            if isinstance(meta.get(current_key), dict):
                if ":" in stripped:
                    key, value = stripped.split(":", 1)
                    meta[current_key][key.strip()] = clean_value(value)
                continue
            if isinstance(meta.get(current_key), str):
                meta[current_key] = f"{meta[current_key]} {clean_value(stripped)}".strip()
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key
        if not value:
            meta[key] = {}
        elif value.startswith("[") and value.endswith("]"):
            meta[key] = [clean_value(item) for item in value[1:-1].split(",") if clean_value(item)]
        else:
            meta[key] = clean_value(value)

    return meta, body, frontmatter_text


def parse_list_of_dicts(frontmatter: str, key: str) -> list[dict[str, str]]:
    lines = frontmatter.splitlines()
    in_block = False
    items: list[dict[str, str]] = []
    current: dict[str, str] | None = None

    for line in lines:
        if line.startswith(f"{key}:"):
            in_block = True
            continue
        if not in_block:
            continue
        if line and not line.startswith((" ", "-")):
            break
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("- "):
            if current:
                items.append(current)
            current = {}
            stripped = stripped[2:].strip()
        if current is None or ":" not in stripped:
            continue
        item_key, value = stripped.split(":", 1)
        current[item_key.strip()] = clean_value(value)

    if current:
        items.append(current)
    return items


def first_paragraph(text: object, max_chars: int = 520) -> str:
    if not isinstance(text, str):
        return ""
    text = re.sub(r"<br\s*/?>", "\n\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    paragraphs = [re.sub(r"\s+", " ", part).strip() for part in re.split(r"\n\s*\n", text)]
    paragraph = next((part for part in paragraphs if part), "")
    if len(paragraph) <= max_chars:
        return paragraph
    return paragraph[:max_chars].rsplit(" ", 1)[0] + "."


def seconds_to_stamp(value: object) -> str:
    try:
        seconds = int(str(value))
    except ValueError:
        return ""
    minutes, sec = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{sec:02d}"
    return f"{minutes}:{sec:02d}"


def timestamp_url(base_url: object, seconds: object) -> str:
    url = clean_value(base_url)
    if not url:
        return ""
    try:
        sec = int(str(seconds))
    except ValueError:
        return url
    if "youtube.com/watch" in url:
        separator = "&" if "?" in url else "?"
        return f"{url}{separator}t={sec}"
    return url


def transcript_chapters(items: list[dict[str, str]], youtube_url: object) -> list[dict[str, str]]:
    chapters: list[dict[str, str]] = []
    pending: dict[str, str] | None = None

    for item in items:
        header = clean_value(item.get("header"))
        if header:
            if pending:
                pending["url"] = timestamp_url(youtube_url, pending.get("start", ""))
                chapters.append(pending)
            pending = {
                "title": header,
                "start": clean_value(item.get("sec")),
                "end": "",
                "time": clean_value(item.get("time")) or seconds_to_stamp(item.get("sec", "")),
                "url": "",
            }
            continue

        if pending and not pending["start"] and item.get("sec"):
            pending["start"] = clean_value(item.get("sec"))
            pending["time"] = clean_value(item.get("time")) or seconds_to_stamp(item.get("sec", ""))

    if pending:
        pending["url"] = timestamp_url(youtube_url, pending.get("start", ""))
        chapters.append(pending)

    return chapters


def transcript_fallback_chapters(
    items: list[dict[str, str]], youtube_url: object, limit: int = 12
) -> list[dict[str, str]]:
    """Create sparse navigational summaries when transcripts have no headers."""
    candidates = [
        item
        for item in items
        if clean_value(item.get("line")) and clean_value(item.get("sec"))
    ]
    if not candidates:
        return []

    if len(candidates) <= limit:
        selected = candidates
    else:
        step = (len(candidates) - 1) / (limit - 1)
        selected = [candidates[round(index * step)] for index in range(limit)]

    chapters = []
    for index, item in enumerate(selected, start=1):
        line = clean_value(item.get("line")).rstrip("\\").strip()
        excerpt = first_paragraph(line, max_chars=90)
        if not excerpt:
            continue
        start = clean_value(item.get("sec"))
        chapters.append(
            {
                "title": excerpt,
                "start": start,
                "end": "",
                "time": clean_value(item.get("time")) or seconds_to_stamp(start),
                "url": timestamp_url(youtube_url, start),
                "fallback": "transcript",
            }
        )
    return chapters


def as_list(value: object) -> list[str]:
    if isinstance(value, list):
        return [clean_value(item) for item in value if clean_value(item)]
    if isinstance(value, str) and value.strip():
        return [clean_value(value)]
    return []


def normalize_source_topic(value: str) -> str:
    normalized = clean_value(value)
    if normalized.lower() == "date engineering":
        return "data engineering"
    return normalized


EPISODE_FILE_RE = re.compile(r"^e\d+\.yaml$")


def text_value(value: object) -> str:
    """Return a parsed YAML scalar as stripped text (None becomes empty)."""
    if value is None:
        return ""
    return str(value).strip()


def podcast_source_files(source: Path = DEFAULT_PODCAST_SOURCE) -> list[Path]:
    """List episode records in the content repo layout: ``sNN/eMM.yaml``.

    Transcripts live next to each record as ``eMM-transcript.yaml`` and are
    loaded through the record's ``transcript:`` field, so they are not listed.
    """
    if not source.exists():
        return []
    return sorted(
        path
        for path in source.glob("s*/e*.yaml")
        if EPISODE_FILE_RE.match(path.name)
    )


def load_episode_record(path: Path) -> dict[str, object]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"episode record is not a mapping: {path}")
    return data


def record_slug(meta: dict[str, object], path: Path) -> str:
    # Two legacy episodes were published with a doubled ``.md.md`` filename, so
    # their source slug still ends in ``.md``. Podwiki has always keyed them
    # without it; keep that key so existing summaries and citations resolve.
    slug = text_value(meta.get("slug")) or f"{path.parent.name}{path.stem}"
    return slug.removesuffix(".md")


def podcast_slug(path: Path) -> str:
    return record_slug(load_episode_record(path), path)


def find_podcast(selector: str, source: Path = DEFAULT_PODCAST_SOURCE) -> Path:
    """Resolve a slug, an ``sNNeMM`` id, or a unique slug substring to a record path."""
    candidates = [(podcast_slug(path), path) for path in podcast_source_files(source)]
    for slug, path in candidates:
        if slug == selector:
            return path
    for slug, path in candidates:
        if f"{path.parent.name}{path.stem}" == selector.lower():
            return path
    matches = [(slug, path) for slug, path in candidates if selector in slug]
    if len(matches) == 1:
        return matches[0][1]
    if not matches:
        raise FileNotFoundError(f"episode source not found for {selector!r} in {source}")
    choices = ", ".join(slug for slug, _ in matches)
    raise ValueError(f"episode selector {selector!r} is ambiguous: {choices}")


def source_relative_path(path: Path) -> str:
    # ``<repo>/podcasts/sNN/eMM.yaml``: stable regardless of where the content
    # checkout lives, so generated records do not churn between machines.
    return "/".join(path.resolve().parts[-4:])


def string_items(items: object) -> list[dict[str, str]]:
    if not isinstance(items, list):
        return []
    return [
        {str(key): text_value(value) for key, value in item.items()}
        for item in items
        if isinstance(item, dict)
    ]


def load_transcript(path: Path, meta: dict[str, object]) -> list[dict[str, str]]:
    name = text_value(meta.get("transcript"))
    if not name:
        return []
    transcript_path = path.parent / name
    if not transcript_path.exists():
        return []
    data = yaml.safe_load(transcript_path.read_text(encoding="utf-8")) or {}
    segments = data.get("segments") if isinstance(data, dict) else None
    return string_items(segments)


def read_podcast(path: Path) -> dict[str, object]:
    meta = load_episode_record(path)
    clips = string_items(meta.get("quotableClips"))
    transcript_items = load_transcript(path, meta)
    raw_links = meta.get("links")
    links = (
        {str(key): text_value(value) for key, value in raw_links.items()}
        if isinstance(raw_links, dict)
        else {}
    )
    slug = record_slug(meta, path)
    title = text_value(meta.get("title")) or slug.replace("-", " ").title()
    intro = first_paragraph(meta.get("intro") or meta.get("description"))
    chapters = [
        {
            "title": clip.get("name", ""),
            "start": clip.get("startOffset", ""),
            "end": clip.get("endOffset", ""),
            "time": seconds_to_stamp(clip.get("startOffset", "")),
            "url": clip.get("url", ""),
        }
        for clip in clips
        if clip.get("name")
    ]
    if not chapters:
        chapters = transcript_chapters(transcript_items, links.get("youtube", ""))
    if not chapters:
        chapters = transcript_fallback_chapters(transcript_items, links.get("youtube", ""))

    # Legacy flat URL: datatalks.club permanently redirects it to the
    # canonical /podcast/sNN/eMM-<tail> page, and it is the form every
    # existing citation and summary already uses.
    source_url = f"https://datatalks.club/podcast/{slug}.html"

    return {
        "slug": slug,
        "title": title,
        "short": text_value(meta.get("short")),
        "source_episode": source_relative_path(path),
        "source_url": source_url,
        "local_url": source_url,
        "season": text_value(meta.get("season")),
        "episode": text_value(meta.get("episode")),
        "guests": as_list(meta.get("guests")),
        "topics": [normalize_source_topic(topic) for topic in as_list(meta.get("topics"))],
        "description": first_paragraph(meta.get("description")),
        "intro": intro,
        "links": links,
        "chapters": chapters,
        "body": text_value(meta.get("notes")),
    }


def read_people(source: Path = DEFAULT_PEOPLE_SOURCE) -> dict[str, dict[str, object]]:
    people: dict[str, dict[str, object]] = {}
    if not source.exists():
        return people

    for path in sorted(source.glob("*.md")):
        if path.name == "README.md" or path.name.startswith("_"):
            continue
        raw = path.read_text(encoding="utf-8")
        meta, body, _ = split_frontmatter(raw)
        slug = path.stem
        people[slug] = {
            "slug": slug,
            "title": str(meta.get("title") or slug),
            "short": str(meta.get("short") or slug),
            "picture": str(meta.get("picture") or ""),
            "github": str(meta.get("github") or ""),
            "twitter": str(meta.get("twitter") or ""),
            "linkedin": str(meta.get("linkedin") or ""),
            "web": str(meta.get("web") or ""),
            "bio": first_paragraph(body, max_chars=700),
        }
    return people


def read_podcasts(source: Path = DEFAULT_PODCAST_SOURCE) -> list[dict[str, object]]:
    podcasts = [read_podcast(path) for path in podcast_source_files(source)]

    def sort_key(podcast: dict[str, object]) -> tuple[int, int, str]:
        def numeric(value: object) -> int:
            try:
                return int(str(value or "999"))
            except ValueError:
                return 999

        return (
            numeric(podcast.get("season")),
            numeric(podcast.get("episode")),
            str(podcast.get("slug") or ""),
        )

    return sorted(
        podcasts,
        key=sort_key,
    )
