# 🕵️‍♂️ Job Posting Scraper

A robust Python-based data pipeline built for automated web scraping, data serialization, and statistical visualization. 

## 🚀 Core Features

* **Data Extraction:** Utilizes `BeautifulSoup4` to navigate the DOM and extract structured data from unstructured HTML.
* **Automated Persistence:** Converts in-memory Python dictionaries into a persistent `CSV` format using the `Pandas` library.
* **Statistical Analysis:** Performs frequency distribution analysis on job titles to identify high-demand roles.
* **Data Visualization:** Generates a professional-grade horizontal bar chart using `Matplotlib`, ensuring all labels are readable and dashboard-ready.

## 🛠️ Technical Implementation (Under the Hood)

* **User-Agent Spoofing:** Implemented custom headers to mimic a real browser environment and avoid bot detection.
* **Horizontal Rendering:** Solved the common "label overlap" issue by using a horizontal axis (-axis) for categorical data (Job Titles).
* **Memory Management:** Data is stored in a Python list of dictionaries during the scraping phase before being "flushed" to the disk via a Pandas DataFrame for efficiency.

## 📂 Project Structure

* `scraper.py`: The main script containing the `JobInternshipScraper` class.
* `internship_job_postings.csv`: The raw dataset extracted from the web.
* `task_6_visual.png`: A rendered visual insight of the job market trends.

## 📥 Getting Started

1. **Install dependencies:**
```bash
pip install requests beautifulsoup4 pandas matplotlib

```

2. **Execute the pipeline:**
```bash
python scraper.py

