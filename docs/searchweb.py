#!/usr/bin/env python3

import os
import sys
import requests

API_URL = "https://api.search.brave.com/res/v1/web/search"
api_key = "BSAeLLSoVaxpYKnHdW5QejvvCKvcOEB"

def brave_search(query: str, api_key: str, count: int = 5):
    headers = {
        "Accept": "application/json",
        "Accept-Encoding": "gzip",
        "X-Subscription-Token": api_key,
    }
    params = {
        "q": query,
        "count": count,
        "search_lang": "en",
        "country": "GB",
        "safe": "moderate",
    }

    r = requests.get(API_URL, headers=headers, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def main():
    api_key = os.environ.get("BRAVE_API_KEY")
    if not api_key:
        sys.exit("Please set BRAVE_API_KEY in your environment.")

    query = " ".join(sys.argv[1:]) or "Open WebUI Brave Search API"
    data = brave_search(query, api_key, count=5)

    results = data.get("web", {}).get("results", [])
    if not results:
        print("No results returned.")
        return

    for i, item in enumerate(results, start=1):
        title = item.get("title", "(no title)")
        url = item.get("url", "(no url)")
        description = item.get("description", "")
        print(f"{i}. {title}")
        print(f"   {url}")
        if description:
            print(f"   {description}")
        print()

if __name__ == "__main__":
    main()
