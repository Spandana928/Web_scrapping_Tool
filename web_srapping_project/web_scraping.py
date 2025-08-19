import requests
from bs4 import BeautifulSoup
import csv

# Example of scraping the above HTML structure
url = 'https://example.com'  # Replace with the actual URL of the page you want to scrape

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all the titles (h2 tags with class 'article-title')
titles = soup.find_all('h2', class_='article-title')

# Write the titles to a CSV file
with open('output.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Title'])  # CSV header

    for title in titles:
        writer.writerow([title.text.strip()])  # Writing the titles to the CSV file
