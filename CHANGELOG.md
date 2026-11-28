# Changelog

All notable changes to `scrapier-google-maps` are recorded here. This
project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `google-maps` endpoint.

### Added

- `GoogleMaps` and `AsyncGoogleMaps`, with identical surfaces.
- `maps`, `iter_maps` and `maps_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- No `bulk()` method: this endpoint has no job form on the server.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-google-maps` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `query` for the wire's `queries`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **Coordinates are ``lat`` and ``long``** -- not ``lng``, not
``longitude``.

- **There is no ``country`` argument.** The endpoint accepts one and
documents it as ignored, because the country bias comes from the
geocoded ``location``. Rather than offer a control that does nothing,
put the country in ``location``: ``location="Toronto,Ontario,Canada"``.

- **This endpoint has no bulk-job form** -- no Celery task behind it --
so there is no ``bulk()`` method here.

- Places are deduplicated by ``place_id`` across pages, so a walk will
not hand you the same shop twice.

[0.1.0]: https://github.com/devscraper-007/scrapier-google-maps/releases/tag/v0.1.0
