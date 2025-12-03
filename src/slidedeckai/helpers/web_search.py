"""
Web search functionality.
"""
from . import llm_helper

def search_and_scrape(query: str) -> str:
    """
    Perform a web search and scrape the content of the top result.

    Args:
        query: The search query.

    Returns:
        The scraped content as a string.
    """
    search_results = llm_helper.google_search(query)
    if search_results:
        top_result_url = search_results[0]['link']
        return llm_helper.view_text_website(top_result_url)
    return ''
