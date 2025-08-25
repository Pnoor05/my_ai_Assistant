from tools.web_search import search_duckduckgo, scrape_url

def test_search():
    print("🔍 Searching DuckDuckGo...")
    links = search_duckduckgo("local LLM AI assistants", max_results=3)
    for i, link in enumerate(links, 1):
        print(f"{i}. {link}")

def test_scrape():
    print("\n🧽 Scraping first link...")
    links = search_duckduckgo("local LLM AI assistants", max_results=1)
    if links:
        content = scrape_url(links[0])
        print(content)
    else:
        print("No links found.")

if __name__ == "__main__":
    test_search()
    test_scrape()
