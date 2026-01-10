import httpx 
from bs4 import BeautifulSoup
import sys
import re
import pstats

#ВАЛИДАЦИЯ ТИКЕРА!!!!!!
def make_request(ticker):
    url = f"https://finance.yahoo.com/quote/{ticker}/financials/"

    headers = httpx.Headers({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    })

    response = httpx.get(f'{url}', headers=headers)
    if response.status_code != 200:
        raise Exception("url problem")

    return response.text

def parse_html(html):  # суп содержит все елементы html в разобренном виде 
    soup = BeautifulSoup(html, 'html.parser')
    rows = soup.find_all('div', class_=re.compile(r'.*row.*|.*Rw.*')) # тут ищется элементы класса див по 

    return rows

def find_matching_row(rows, field): 
    for row in rows:
        row_text = row.get_text(strip=True).lower()
        if field.lower() in row_text:
            return row
    return None

def extract_numbers(row):  #
    numbers = re.findall(r'[\d,]+\.?\d*', row.get_text())
    if len(numbers) >= 5:
        return numbers[:5]
    return None
   

def cumtime():
    stats = pstats.Stats('profiling-http.prof')  # .prof файл!
    stats.sort_stats('cumulative')
    with open('pstats-cumulative.txt', 'w') as f:
        stats.stream = f
        stats.print_stats(5)
    

def finance(ticker, field):  
    html = make_request(ticker)  #Запрос
        
    rows = parse_html(html)    #Парсинг
    row = find_matching_row(rows, field)  #Поиск строки
        
    if not row:
        raise Exception(f"Поле '{field}' не найдено")
        
    numbers = extract_numbers(row)   #Числа
        
    if not numbers:
        raise Exception(f"Недостаточно данных для '{field}'")
        
    return (field, *numbers)  #Результат

if __name__ == "__main__":
    if len(sys.argv)!= 3:
        raise Exception("недостаточно арг")
    print(finance(sys.argv[1], sys.argv[2]))

    cumtime()


# python -m cProfile -o profiling-http.prof financial_enhanced.py RBLX 'total revenue' -создаем бинарник

#  python financial_enhanced.py RBLX 'total revenue'
     

