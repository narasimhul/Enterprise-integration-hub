"""
transformer.py
--------------
Transforms raw JSON payloads from different API formats
into a unified, normalized schema for downstream consumers.
"""


SUPPORTED_FORMATS = ["weather_api", "news_api", "jokes_api"]


def transform_data(source_format: str, data: dict) -> dict:
    """
    Transform raw API data into a normalized schema.

    Args:
        source_format (str): The source API format identifier.
        data (dict): Raw JSON data from the external API.

    Returns:
        dict: Normalized data in unified schema.
    """
    transformers = {
        "weather_api": _transform_weather,
        "news_api": _transform_news,
        "jokes_api": _transform_jokes,
    }

    if source_format not in transformers:
        return {
            "error": f"Unsupported format '{source_format}'. Supported: {SUPPORTED_FORMATS}"
        }

    return transformers[source_format](data)


def _transform_weather(data: dict) -> dict:
    """Normalize weather API response."""
    return {
        "type": "weather",
        "location": data.get("city") or data.get("location", "Unknown"),
        "temperature": {
            "celsius": data.get("temperature_c") or data.get("temp_c"),
            "fahrenheit": data.get("temperature_f") or data.get("temp_f"),
        },
        "conditions": data.get("description") or data.get("weather_description"),
        "humidity_percent": data.get("humidity"),
        "wind_kmph": data.get("wind_speed_kmph") or data.get("wind_speed"),
    }


def _transform_news(data: dict) -> dict:
    """Normalize news API response."""
    articles = data.get("top_stories") or data.get("articles") or []
    return {
        "type": "news",
        "article_count": len(articles),
        "articles": [
            {
                "title": a.get("title"),
                "link": a.get("url") or a.get("link"),
                "author": a.get("by") or a.get("author"),
                "score": a.get("score"),
            }
            for a in articles
        ],
    }


def _transform_jokes(data: dict) -> dict:
    """Normalize jokes API response."""
    return {
        "type": "joke",
        "category": data.get("type") or data.get("category", "general"),
        "question": data.get("setup") or data.get("question"),
        "answer": data.get("punchline") or data.get("answer"),
    }
