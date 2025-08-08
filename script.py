from bs4 import BeautifulSoup
import requests
# Requesting source file
url = "https://www.iare.ac.in/"
page = requests.get(url)

# Get the response status
print(page.status_code)

# Parse the page content
soup = BeautifulSoup(page.content, "html.parser")
print(soup.prettify())

# Find the div with class 'field-content'
title_div = soup.find('div', class_='field-content')
with open("script.txt", "w", encoding="utf-8") as file:
    if title_div:
        for tag in title_div.find_all('td'):
            h2_text = tag.get_text(strip=True)
            print(h2_text)
            file.write(h2_text+ "\n")
    else:
        print("No matching div found.")
