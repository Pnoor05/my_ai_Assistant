from googlesearch import search

def web_search(query, num_results=3):
    try:
        return "🔍 Results:\n" + "\n".join([
            f"{i+1}. {url}" 
            for i, url in enumerate(search(query, num_results=num_results))
        ])
    except Exception as e:
        return f"❌ Search failed: {str(e)}"