import subprocess
from datetime import datetime
from typing import Optional

from material.extensions import emoji as material_emoji


def _git_iso_date(path: str) -> Optional[str]:
    try:
        # %cI: committer date, strict ISO 8601
        out = subprocess.check_output([
            "git", "log", "-1", "--format=%cI", path
        ], stderr=subprocess.DEVNULL, text=True).strip()
        # Validate/normalize
        if out:
            # Ensure it's parseable; then return as ISO 8601 (unchanged)
            datetime.fromisoformat(out.replace("Z", "+00:00"))
            return out
    except Exception:
        pass
    return None


def on_page_markdown(markdown, page, config, files):
    # If the page has no explicit date, fill it with last git commit time
    meta = getattr(page, "meta", {}) or {}
    if "date" not in meta:
        src = getattr(page.file, "abs_src_path", None)
        if src:
            iso = _git_iso_date(src)
            if iso:
                # mkdocs-rss-plugin detects 'date' in page.meta
                meta["date"] = iso
                page.meta = meta
    return markdown


def on_config(config):
    for extension in config.get("markdown_extensions", []):
        if not isinstance(extension, dict):
            continue
        options = extension.get("pymdownx.emoji")
        if not isinstance(options, dict):
            continue
        if options.get("emoji_index") == "material.extensions.emoji.twemoji":
            options["emoji_index"] = material_emoji.twemoji
        if options.get("emoji_generator") == "material.extensions.emoji.to_svg":
            options["emoji_generator"] = material_emoji.to_svg
    return config
