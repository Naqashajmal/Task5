import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import time

class UltimateScraper:
    def __init__(self):
        self.base_url = "https://quotes.toscrape.com"
        self.current_page_url = "/"
        self.headers = {"User-Agent": "Mozilla/5.0"}
        self.all_data = []

    def scrape_everything(self):
        #The Loop follows the 'Next' button until the end of the site
        while self.current_page_url:
            full_url = self.base_url + self.current_page_url
            print(f"Scraping: {full_url}")
            
            response = requests.get(full_url, headers=self.headers)
            if response.status_code != 200:
                print("Connection lost.")
                break
                
            soup = BeautifulSoup(response.text, 'html.parser')
            quotes = soup.find_all('div', class_='quote')

            for q in quotes:
                self.all_data.append({
                    "Quote": q.find('span', class_='text').text,
                    "Author": q.find('small', class_='author').text,
                    "Tags": [tag.text for tag in q.find_all('a', class_='tag')]
                })

#Logic to find the 'Next' button
            next_btn = soup.find('li', class_='next')
            if next_btn:
                self.current_page_url = next_btn.find('a')['href']
        #Under the hood a polite scraper and wait a split second
                time.sleep(0.5) 
            else:
                self.current_page_url = None #stop when no 'Next' button exists

        print(f"\nTotal Items Extracted: {len(self.all_data)}")

    def save_and_plot(self):
        if not self.all_data:
            return

        # ave  CSV
        df = pd.DataFrame(self.all_data)
        df.to_csv("final_scraped_data.csv", index=False)
        print("💾 File saved as: final_scraped_data.csv")

        #Analysis
        top_authors = df['Author'].value_counts().head(10)

        
        plt.style.use('dark_background') 
        plt.figure(figsize=(12, 7))
        
      
        top_authors.sort_values().plot(kind='barh', color='cyan', edgecolor='white')
        
        plt.title('Top 10 Authors by Quote Frequency', fontsize=16, color='yellow')
        plt.xlabel('Number of Quotes', fontsize=12)
        plt.ylabel('Author', fontsize=12)
        
        plt.grid(axis='x', linestyle='--', alpha=0.7)
        plt.tight_layout()
        
        plt.savefig('final_analysis_visual.png')
        print("📊 Professional chart saved as: final_analysis_visual.png")
        plt.show()

if __name__ == "__main__":
    scraper = UltimateScraper()
    scraper.scrape_everything()
    scraper.save_and_plot()