import requests
from bs4 import BeautifulSoup
import sys
import time
import re

def finance(ticker, field):
    url = f"https://finance.yahoo.com/quote/{ticker}/financials/"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }
    
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f"URL не существует: {response.status_code}")
    
    time.sleep(5)  
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    rows = soup.find_all('div', class_=re.compile(r'.*row.*|.*Rw.*'))
    
    for row in rows:
        row_text = row.get_text(strip=True).lower()
        if field.lower() in row_text:
            numbers = re.findall(r'[\d,]+\.?\d*', row.get_text())
            if len(numbers) >= 5:
                values = [num for num in numbers[:5]]
                return (field, *values)
    
    raise Exception(f"Поле '{field}' не найдено")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise Exception('недостаточно аргументов')

    print(finance(sys.argv[1], sys.argv[2]))