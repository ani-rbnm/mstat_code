import json
import textwrap
import urllib.request

API_URL = "https://en.wikipedia.org/api/rest_v1/page/random/summary"


def main():

    request = urllib.request.Request(
        API_URL, headers={"User-Agent": "Sample/0.1 me@example.com"}
    )
    with urllib.request.urlopen(request) as response:
        data = json.load(response)

    print(data["title"], end="\n\n")
    print(textwrap.fill(data["extract"]))


if __name__ == "__main__":
    main()
