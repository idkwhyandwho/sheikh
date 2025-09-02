import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import logging

logger = logging.getLogger(__name__)

def get_soup(url):
    """Fetches a url and returns a BeautifulSoup object."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {url}: {e}")
        return None

def parse_books(soup):
    """Parses a soup object to extract book data."""
    books = []
    book_pods = soup.find_all('article', class_='product_pod')
    for book in book_pods:
        try:
            title = book.h3.a['title']
            price_text = book.find('p', class_='price_color').text
            rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
            rating_class = book.find('p', class_='star-rating')['class'][1]
            rating = rating_map.get(rating_class, 0)
            availability = book.find('p', class_='instock availability').text.strip()

            books.append({
                'title': title,
                'price': price_text,
                'rating': rating,
                'availability': availability
            })
        except (AttributeError, KeyError) as e:
            logger.warning(f"Could not parse a book entry fully: {e}")
            continue
    return books

def scrape_all_books():
    """Scrapes all books from books.toscrape.com."""
    base_url = 'http://books.toscrape.com/'
    current_url = urljoin(base_url, 'catalogue/page-1.html')
    all_books = []

    while current_url:
        logger.info(f"Scraping {current_url}")
        soup = get_soup(current_url)
        if not soup:
            break

        scraped_books = parse_books(soup)
        if not scraped_books:
            logger.warning(f"No books found on page: {current_url}")
        all_books.extend(scraped_books)

        next_page_element = soup.find('li', class_='next')
        if next_page_element and next_page_element.a:
            next_page_href = next_page_element.a['href']
            current_url = urljoin(current_url, next_page_href)
        else:
            logger.info("No more pages to scrape.")
            current_url = None

    return all_books

# This file is intended to be used as a module.
# The main execution logic is in main.py.
