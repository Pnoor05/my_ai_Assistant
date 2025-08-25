from diskcache import Cache
from .code_analysis import analyze_code  # Add this import

code_cache = Cache('~/.ai_assistant_cache')

@code_cache.memoize()
def analyze_code_cached(code: str):
    """Cached version of analysis"""
    return analyze_code(code)  # Now properly imported