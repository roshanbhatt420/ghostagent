import requests
from bs4 import BeautifulSoup

import requests

def scrape_complex_site(url):
    print(f"👀 Fetching via Jina Reader: {url}...")
    
    # We use Jina Reader as a proxy. It handles the heavy lifting/JS.
    jina_url = f"https://r.jina.ai/{url}"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'X-Retain-Images': 'none' # Optional: tells Jina to skip images
    }
    
    try:
        response = requests.get(jina_url, headers=headers)
        
        if response.status_code == 200:
            # Jina returns clean Markdown text directly
            return response.text
        else:
            return f"Error: Failed to fetch. Status code {response.status_code}"
            
    except Exception as e:
        return f"Error: {e}"

# Test it
# content = scrape_complex_site("https://medium.com/@some_author/some_article")
# print(content[:500])
    
if __name__=="__main__":
    article_url="https://www.linkedin.com/jobs/view/4325384334/?alternateChannel=search&eBP=NOT_ELIGIBLE_FOR_CHARGING&refId=eR91J39b4jaVeJA9K6ZSBg%3D%3D&trackingId=XKrb3%2FSCcMuGcS%2FdxyQqrw%3D%3D"

    data=scrape_complex_site(article_url)
    print(data)