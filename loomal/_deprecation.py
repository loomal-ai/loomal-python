"""Deprecation + migration helpers for the loomal-sdk compatibility shim.

``loomal-sdk`` is now a thin compatibility shim that nudges users toward
``mailgent-sdk``. These helpers keep existing integrations working (env vars,
explicit base URLs) while defaulting to the new ``api.mailgent.dev`` host and
emitting a one-time deprecation notice on first client construction.
"""

from __future__ import annotations

import os
from typing import Optional

from loomal._http import DEFAULT_BASE_URL

DEPRECATION_MESSAGE = (
    "loomal-sdk is deprecated; migrate to mailgent-sdk "
    "(https://docs.mailgent.dev/migrate). Now defaults to api.mailgent.dev."
)

# Module-level guard so the deprecation notice is emitted at most once per
# process, no matter how many clients are constructed.
_warned = False


def resolve_base_url(explicit: Optional[str]) -> str:
    """Resolve the API base URL, preferring MAILGENT_* with LOOMAL_* fallback."""
    return (
        explicit
        or os.environ.get("MAILGENT_API_URL")
        or os.environ.get("LOOMAL_API_URL")
        or DEFAULT_BASE_URL
    )
