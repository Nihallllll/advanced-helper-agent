import os
from firecrawl import FirecrawlApp , ScrapeOptions
from dotenv import load_dotenv

load_dotenv()

class FirceCrawlService:
    def __init__(self):
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            return ValueError("Missing api key")
        self.app =FirecrawlApp()
    
    def search_companies(self, query :str , num_results : int = 5) :
        try:
            result =self.app.search(
                query=query,
                limit=num_results,
                scrape_options=ScrapeOptions(
                    format=["markdown"]
                )
            )
            return result
        except Exception as e:
            print("error :" , e)
            return[]
        
    def search_company_pages(self,url:str):
        try: 
            result =self.app.scrape(
                url,
                formats=["markdown"]
            )
            return result
        except Exception as e :
            print("error : " , e)
            return None