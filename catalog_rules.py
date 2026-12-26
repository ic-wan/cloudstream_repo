"""Shared catalog normalization and adult-provider filtering rules."""

import re

ALLOWED_LANGUAGES = {"id", "en"}
CATEGORY_ORDER = [
    "Movie", "Series", "Anime", "Cartoon", "Asian Drama",
    "Livestream", "Documentary", "Torrent", "Audio", "Others",
]
ALLOWED_CATEGORIES = set(CATEGORY_ORDER)

ADULT_NAME_TERMS = (
    "porn", "porno", "bokep", "hentai", "xxx", "erotic", "adult", "nsfw",
    "jav", "xhamster", "xvideos", "pornhub", "missav", "redtube",
    "sex", "sext", "nude", "nudity", "onlyfans", "rule34", "nekopoi",
)

CATEGORY_MAP = {
    "movie": "Movie", "movies": "Movie",
    "series": "Series", "tvseries": "Series", "tv series": "Series",
    "anime": "Anime", "animemovie": "Anime", "ova": "Anime",
    "cartoon": "Cartoon", "cartoons": "Cartoon",
    "asiandrama": "Asian Drama", "asian drama": "Asian Drama",
    "live": "Livestream", "tvlive": "Livestream", "live tv": "Livestream",
    "livetv": "Livestream", "livestream": "Livestream", "live stream": "Livestream",
    "sport": "Livestream", "sports": "Livestream", "sports tv": "Livestream",
    "sportstv": "Livestream", "sports channel": "Livestream", "sports channels": "Livestream",
    "tv": "Livestream", "channel": "Livestream", "channels": "Livestream",
    "tv channel": "Livestream", "tv channels": "Livestream",
    "tvchannel": "Livestream", "tvchannels": "Livestream",
    "television": "Livestream", "television channel": "Livestream",
    "television channels": "Livestream",
    "documentary": "Documentary", "documentaries": "Documentary",
    "torrent": "Torrent",
    "audio": "Audio", "music": "Audio",
    "others": "Others", "other": "Others", "all": "Others", "custommedia": "Others",
}


def is_adult_name(*values):
    """Detect adult provider identifiers while avoiding Java false positives."""
    for value in values:
        raw = str(value or "").casefold()
        compact = re.sub(r"[^a-z0-9]+", "", raw)
        for term in ADULT_NAME_TERMS:
            if term == "sex":
                if compact.startswith("sex") or re.search(r"(^|[^a-z0-9])sex([^a-z0-9]|$)", raw):
                    return True
            elif term == "jav":
                if ((compact.startswith("jav") and not compact.startswith("java"))
                        or re.search(r"(^|[^a-z0-9])jav([^a-z0-9]|$)", raw)):
                    return True
            elif term in compact:
                return True
    return False


def is_nsfw(item):
    if not isinstance(item, dict):
        return False
    provider_file = str(item.get("url", "")).rsplit("/", 1)[-1]
    if is_adult_name(item.get("name"), item.get("internalName"), provider_file):
        return True
    values = item.get("tvTypes", [])
    if isinstance(values, str):
        values = [values]
    if not isinstance(values, list):
        return False
    return any(
        part.strip().casefold() == "nsfw"
        for value in values
        for part in re.split(r"[,;|]", str(value))
    )


def normalize_tv_types(raw_types, override=None):
    """Return (categories, original values, unknown values, needs_review)."""
    raw_values = raw_types if isinstance(raw_types, list) else (
        [raw_types] if isinstance(raw_types, str) else []
    )
    original = []
    for value in raw_values:
        original.extend(
            part.strip() for part in re.split(r"[,;|]", str(value)) if part.strip()
        )

    assigned, unknown = set(), []
    for value in original:
        key = re.sub(r"\s+", " ", value.casefold()).strip()
        compact = re.sub(r"[^a-z0-9]+", "", key)
        category = CATEGORY_MAP.get(key) or CATEGORY_MAP.get(compact)
        if category:
            assigned.add(category)
        else:
            unknown.append(value)

    if unknown or not assigned:
        assigned.add("Others")

    if override is None:
        categories = [name for name in CATEGORY_ORDER if name in assigned]
    else:
        selected = set(override)
        invalid = selected - ALLOWED_CATEGORIES
        if invalid:
            raise ValueError(f"Kategori override tidak valid: {sorted(invalid)}")
        categories = [name for name in CATEGORY_ORDER if name in selected]

    if not categories:
        categories = ["Others"]

    needs_review = not original or bool(unknown)
    return categories, original, unknown, needs_review
