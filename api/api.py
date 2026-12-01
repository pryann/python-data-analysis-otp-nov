import json
import urllib
import urllib.error
import urllib.request


def fetch_data(url):
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return json.load(response)
    except (urllib.error.URLError, TimeoutError) as err:
        print(f"API error: {err}")
        return None


if __name__ == "__main__":
    result = fetch_data("https://jsonplaceholder.typicode.com/posts/1")
    print(type(result))
    print(result)
