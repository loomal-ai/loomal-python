from __future__ import annotations

import os
import warnings
from typing import Optional

from loomal._http import SyncHttpClient, AsyncHttpClient
from loomal import _deprecation
from loomal._deprecation import DEPRECATION_MESSAGE, resolve_base_url
from loomal.resources.platform_identities import PlatformIdentitiesResource, AsyncPlatformIdentitiesResource


class LoomalPlatform:
    """Synchronous Loomal Platform client for identity management."""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None,
                 timeout: float = 30.0) -> None:
        if not _deprecation._warned:
            _deprecation._warned = True
            warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)

        resolved_key = (api_key or os.environ.get("MAILGENT_PLATFORM_KEY")
                        or os.environ.get("LOOMAL_PLATFORM_KEY"))
        if not resolved_key:
            raise ValueError(
                "Platform key is required. Pass api_key= or set "
                "MAILGENT_PLATFORM_KEY (or LOOMAL_PLATFORM_KEY) env var.")

        http = SyncHttpClient(
            base_url=resolve_base_url(base_url),
            api_key=resolved_key, timeout=timeout,
        )
        self.identities = PlatformIdentitiesResource(http)
        self._http = http

    def close(self) -> None:
        self._http.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class AsyncLoomalPlatform:
    """Asynchronous Loomal Platform client for identity management."""

    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None,
                 timeout: float = 30.0) -> None:
        if not _deprecation._warned:
            _deprecation._warned = True
            warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)

        resolved_key = (api_key or os.environ.get("MAILGENT_PLATFORM_KEY")
                        or os.environ.get("LOOMAL_PLATFORM_KEY"))
        if not resolved_key:
            raise ValueError(
                "Platform key is required. Pass api_key= or set "
                "MAILGENT_PLATFORM_KEY (or LOOMAL_PLATFORM_KEY) env var.")

        http = AsyncHttpClient(
            base_url=resolve_base_url(base_url),
            api_key=resolved_key, timeout=timeout,
        )
        self.identities = AsyncPlatformIdentitiesResource(http)
        self._http = http

    async def close(self) -> None:
        await self._http.close()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        await self.close()
