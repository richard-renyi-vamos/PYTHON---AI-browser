import requests
from urllib.parse import urlparse

def fetch_webpage_content(url):
    """Fetches the raw HTML content of a given URL."""
    # Ensure the URL has a scheme (http or https)
    if not urlparse(url).scheme:
        url = "https://" + url

    print(f"-> Attempting to fetch content from: {url}")
    try:
        # Set a User-Agent to mimic a real browser, which helps avoid some blocks
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)

        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()

        print("-> Fetch successful.")
        return response.text

    except requests.exceptions.RequestException as e:
        print(f"-> An error occurred while fetching the page: {e}")
        return None

def process_content_with_ai(html_content):
    """
    CONCEPTUAL AI PROCESSING FUNCTION:
    In a real AI browser, this is where you would call an LLM API 
    (e.g., using 'google-genai' or 'openai' libraries) to summarize 
    the content, extract information, or answer questions about it.

    For this example, we'll simulate the AI's output.
    """
    if not html_content:
        return "No content to process."

    # --- Start of Mock AI Logic ---
    # To keep it simple and fast, we'll just check for a few keywords
    # and report the size.
    
    content_length = len(html_content)
    
    # Simple keyword detection
    summary = ["Analysis Report:"]
    
    if "python" in html_content.lower():
        summary.append("  - **Topic Alert:** 'Python' language mentioned.")
    
    if "business" in html_content.lower():
        summary.append("  - **User Interest Alert (Business):** Relevant topic detected.")

    if "health" in html_content.lower() or "nature" in html_content.lower():
        summary.append("  - **User Interest Alert (Health/Nature):** Relevant topics detected.")
    
    if len(summary) == 1: # Only has the header
        summary.append("  - General content, no specific keywords detected in this simple mock.")

    summary.append(f"  - **Content Size:** {content_length} characters (HTML).")

    # This is where a REAL LLM would generate a coherent summary.
    return "\n".join(summary)
    # --- End of Mock AI Logic ---


def simple_ai_browser():
    """Main function to run the command-line AI Browser."""
    print("--- Simple Command-Line AI Browser ---")
    print("   (Enter 'quit' to exit)")
    
    while True:
        user_input = input("\nEnter URL (e.g., example.com): ").strip()

        if user_input.lower() == 'quit':
            print("\nExiting AI Browser. Goodbye!")
            break

        if not user_input:
            continue
        
        # 1. Fetch the content
        html_content = fetch_webpage_content(user_input)
        
        if html_content:
            # 2. Process the content with the conceptual "AI"
            ai_summary = process_content_with_ai(html_content)
            
            # 3. Display Results
            print("\n" + "="*50)
            print(">>> RAW HTML CONTENT (First 500 chars):")
            print(html_content[:500] + ("..." if len(html_content) > 500 else ""))
            print("\n" + "="*50)
            print(">>> AI-PROCESSED SUMMARY:")
            print(ai_summary)
            print("="*50)

if __name__ == "__main__":
    simple_ai_browser()
