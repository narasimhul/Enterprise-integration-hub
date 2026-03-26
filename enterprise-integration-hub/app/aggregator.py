import requests

# Public mock/free API endpoints used for demonstration
API_REGISTRY = {
    "jokes": "https://official-joke-api.appspot.com/random_joke",
    "weather": "https://wttr.in/{city}?format=j1",
    "news": "https://hacker-news.firebaseio.com/v0/topstories.json",
}


def aggregate_responses(target: str, params: dict) -> dict:
    """
    Route to the appropriate external API and return a normalized response.

    Args:
        target (str): API target key (e.g., 'jokes', 'weather', 'news')
        params (dict): Optional parameters for the API call

    Returns:
        dict: Normalized response payload
    """
    if target not in API_REGISTRY:
        return {"error": f"Unknown target '{target}'. Available: {list(API_REGISTRY.keys())}"}

    url = API_REGISTRY[target]

    try:
        if target == "weather":
            city = params.get("city", "London")
            url = url.format(city=city)
            response = requests.get(url, timeout=5)
            data = response.json()
            return _normalize_weather(data, city)

        elif target == "jokes":
            response = requests.get(url, timeout=5)
            data = response.json()
            return _normalize_joke(data)

        elif target == "news":
            response = requests.get(url, timeout=5)
            story_ids = response.json()[:5]  # Top 5 stories
            stories = []
            for story_id in story_ids:
                story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
                story_resp = requests.get(story_url, timeout=5)
                stories.append(story_resp.json())
            return _normalize_news(stories)

    except requests.exceptions.RequestException as e:
        return {"error": f"Failed to reach '{target}' API: {str(e)}"}


# --- Normalization helpers ---

def _normalize_weather(data: dict, city: str) -> dict:
    try:
        current = data["current_condition"][0]
        return {
            "source": "wttr.in",
            "city": city,
            "temperature_c": current["temp_C"],
            "temperature_f": current["temp_F"],
            "description": current["weatherDesc"][0]["value"],
            "humidity": current["humidity"],
            "wind_speed_kmph": current["windspeedKmph"],
        }
    except (KeyError, IndexError):
        return {"source": "wttr.in", "raw": data}


def _normalize_joke(data: dict) -> dict:
    return {
        "source": "official-joke-api",
        "id": data.get("id"),
        "type": data.get("type"),
        "setup": data.get("setup"),
        "punchline": data.get("punchline"),
    }


def _normalize_news(stories: list) -> dict:
    items = []
    for s in stories:
        if s:
            items.append({
                "id": s.get("id"),
                "title": s.get("title"),
                "url": s.get("url"),
                "score": s.get("score"),
                "by": s.get("by"),
            })
    return {"source": "hacker-news", "top_stories": items}
