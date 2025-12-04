from pprint import pprint
import requests

API_KEY = "tu api key aquí"
API_ENDPOINT = "https://newsapi.org/v2/everything"
API_TIMEOUT = 30
DEFAULT_LANGUAGE = "en"


def get_news_from_newsapi(query, api_key=API_KEY, **kwargs):
    try:
        url = API_ENDPOINT
        params = {
            "q": query,
            "apiKey": api_key,
            **kwargs,
        }
        return requests.get(url, params=params)
    except requests.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
    except requests.Timeout as e:
        print(f"Request timed out: {e}")
    except requests.ConnectionError as e:
        print(f"Connection error: {e}")
    except requests.HTTPError as e:
        pprint(f"HTTP error: {e}")
    except requests.RequestException as e:
        print(f"Request error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


response = get_news_from_newsapi(
    "Python", language=DEFAULT_LANGUAGE, timeout=API_TIMEOUT
)
response_data = response.json()
pprint(response_data)
