"""Headline fetching via NewsAPI."""

from typing import List

import requests

API_URL = "https://newsapi.org/v2/top-headlines"


class NewsError(Exception):
    pass


def fetch_headlines(api_key: str, country: str = "in", limit: int = 5) -> List[str]:
    if not api_key:
        raise NewsError("No news API key is configured.")
    try:
        resp = requests.get(
            API_URL,
            params={"country": country, "pageSize": limit, "apiKey": api_key},
            timeout=10,
        )
    except requests.RequestException as exc:
        raise NewsError("I couldn't reach the news service.") from exc
    if resp.status_code != 200:
        raise NewsError(f"The news service returned an error ({resp.status_code}).")
    articles = resp.json().get("articles", [])
    return [a["title"] for a in articles if a.get("title")][:limit]
