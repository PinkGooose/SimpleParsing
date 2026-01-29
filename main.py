import requests
from bs4 import BeautifulSoup
import random

page = random.randint(1, 10)

url = f'http://quotes.toscrape.com/page/{page}/'
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.find_all('div', class_='quote')

    random_quote_block = random.choice(quotes)

    text = random_quote_block.find('span', class_='text').text
    author = random_quote_block.find('small', class_='author').text

    print('Random quote of this day:')
    print(f'{author} says:\n{text}\n')

else:
    print(f'Error: {response.status_code}')
