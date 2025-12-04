import json
from urllib import parse, request
from pprint import pprint

import requests

API_KEY = "YOUR_API_KEY"
BASE_URL = "BASE_URL_OF_NEWS_API"  # Url of news api.
API_TIMEOUT = 10


def fetch_news(api_key: str, query: str, timeout: int = 10):
    params = {
        "q": query,
        "apiKey": api_key,
    }
    query_string = parse.urlencode(params)
    url = f"{BASE_URL}?{query_string}"

    # Send request.
    with request.urlopen(url, timeout=timeout) as resp:
        data_bytes = resp.read()  # Raw response in bytes.

    # Decode and parse data.
    data_text = data_bytes.decode("utf-8")
    data = json.loads(data_text)
    return data


def get_news_from_newsapi(query, api_key=API_KEY, timeout=API_TIMEOUT):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "apiKey": api_key,
    }
    try:
        response = requests.get(url, params=params, timeout=timeout)
        # print("Response status code:", response.status_code)
        # response.raise_for_status()
        return response.json()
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
    finally:
        if response:
            response.close()
        print("Close connection.")


result = get_news_from_newsapi("Python")
# pprint(result)

# docs.python.org\3.13\library\exceptions.html
# MyPy https://mypy.readthedocs.io/en/stable/ video number 14
# MyPy is used to check the code for errors.


from typing import Any
def fetch_news(api_name: str, *args: Any, **kwargs: Any) -> dict[str, Any] | str:
    """Funcion flexible para conectar con la API de noticias"""
    base_config: dict[str, int] = {
        "timeout": 30,
        "retries": 3,
    }

    config: dict[str, Any] = {
        **base_config,
        **kwargs,
    }

    api_clients: dict[str, Any] = {
        "newsapi": "newsapi_client",
        "guardian": "guardian_client",
    }

    client: Any = api_clients[api_name]
    return client(*args, **config)


def api_with_docstring() -> None:
    """
    DESCRIPTION
    ARGS
    RETURNS
    RAISES OR EXCEPTIONS
    EXAMPLES
    """
    pass

def api_without_docstring() -> None:
    pass

print(api_with_docstring.__doc__)
print(api_without_docstring.__doc__)



# Example of an method with excelent docstring, including short and long description, args, returns, raises and examples.
def clean_text(text: str) -> str:
    """
    Clean text by removing punctuation and converting to lowercase.
    
    This function removes punctuation and converts text to lowercase.

    Args:
        text (str): Text to clean.

    Returns:
        str: Cleaned text.

    Raises:
        TypeError: If text is not a string.

    Examples:
        >>> clean_text("Hello World!")
        'hello world'
        
        >>> clean_text("Hello World! 123")
        'hello world 123'
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return text.lower().strip()