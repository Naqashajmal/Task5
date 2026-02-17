import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

class Scraper:
    def __init__(self):
        self.url = "https://realpython.github.io/fake-jobs/"
        self.headers = {"User-Agent": "Mozilla/5.0"}
        self.jobs_data = []

    def scrape_jobs(self):
        print(f"Connecting to Job Board...")
        response = requests.get(self.url, headers=self.headers)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            cards = soup.find_all('div', class_='card-content')

            for card in cards:
                title = card.find('h2', class_='title').text.strip()
                company = card.find('h3', class_='company').text.strip()
                location = card.find('p', class_='location').text.strip()
                
                self.jobs_data.append({
                    "Job Title": title,
                    "Company": company,
                    "Location": location
                })
            print(f"SUCCESS! Extracted {len(self.jobs_data)} Job Postings.")
        else:
            print("Connection Failed.")

    def save_and_visualize(self):
        if not self.jobs_data:
            return

        df = pd.DataFrame(self.jobs_data)
        df.to_csv("internship_job_postings.csv", index=False)
        print("💾 File saved: internship_job_postings.csv")

        top_titles = df['Job Title'].value_counts().head(10)
        
        plt.style.use('seaborn-v0_8-darkgrid') 
        plt.figure(figsize=(12, 8))
        
        top_titles.sort_values().plot(kind='barh', color='darkorange', edgecolor='black')
        
        plt.title('Market Analysis: Top 10 Job Roles', fontsize=16, fontweight='bold')
        plt.xlabel('Number of Openings', fontsize=12)
        plt.ylabel('Position', fontsize=12)
        
        plt.tight_layout()
        plt.savefig('task_6_visual.png')
        print("📊 Visual saved: task_6_visual.png")
        plt.show()

if __name__ == "__main__":
    app = Scraper()
    app.scrape_jobs()
    app.save_and_visualize()