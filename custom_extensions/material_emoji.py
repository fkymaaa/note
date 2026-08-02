"""Material emoji wrapper for MkDocs/Markdown configuration.

This avoids YAML-specific Python tags while still using the callables expected
by pymdownx.emoji at import time.
"""

from material.extensions.emoji import to_svg, twemoji
from pymdownx.emoji import EmojiExtension


def makeExtension(*args, **kwargs):
    """Create the emoji extension with Material for MkDocs defaults."""

    kwargs.setdefault("emoji_index", twemoji)
    kwargs.setdefault("emoji_generator", to_svg)
    return EmojiExtension(*args, **kwargs)
