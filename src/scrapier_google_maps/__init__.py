"""Official Python client for the Scrapier ``google-maps`` endpoint.

Scrape Google Maps place results with ratings, phones and addresses.

Walks Google Maps place results for a keyword in an area, twenty a page,
with the rating, the phone, the website and the address pre-split into
components.

::

    from scrapier_google_maps import GoogleMaps

    client = GoogleMaps(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    for place in client.iter_maps("coffee shops",
                                  location="Austin,Texas",
                                  max_items=60):
        print(place["name"], place["avg_rating"],
              place["phone"], place["lat"], place["long"])

This endpoint has no bulk-job form on the server, so there is no
``bulk()`` method here.

:class:`AsyncGoogleMaps` is the same surface, awaited.

One package per endpoint: this one wraps ``google-maps`` and nothing
else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncGoogleMaps
from .client import GoogleMaps
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .models import Page

__all__ = [
    "__version__",
    "GoogleMaps",
    "AsyncGoogleMaps",
    "Page",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
]
