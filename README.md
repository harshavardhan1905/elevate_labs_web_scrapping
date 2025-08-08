# Web Scraping Example - IARE Website

This Python script scrapes the **IARE website** ([https://www.iare.ac.in/](https://www.iare.ac.in/)) and extracts all `<h2>` headings inside the `div` with the class `field-content`.  
The extracted text is printed to the console and saved into a `output.txt` file.

## 📌 Features
- Fetches HTML content from a website using `requests`.
- Parses HTML using `BeautifulSoup`.
- Extracts specific headings.
- Saves the extracted data to a `.txt` file.

## 🛠 Requirements
Make sure you have the following Python packages installed:

```bash
pip install requests beautifulsoup4
