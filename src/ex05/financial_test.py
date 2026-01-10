import pytest 
from financial import make_request, parse_html, find_matching_row, extract_numbers, finance



#test finance
def test_finance():
    result = finance('MSFT', 'Total Revenue')
    assert result[0] == "Total Revenue"
    assert len(result) == 6
    assert all(isinstance(x, str) for x in result[1:])

def test_finance_type():
    result = finance('MSFT', 'Total Revenue')
    assert isinstance(result, tuple)

def test_finance_invalid_ticker():
    with pytest.raises(Exception):
        finance('INVALID123', 'Total Revenue')

#test make req

def test_make_request_success():
    html = make_request('MSFT')
    assert isinstance(html, str)
    assert len(html) > 0

def test_make_request_invalid_ticker():
    """Проверяет ошибку для несуществующего тикера"""
    with pytest.raises(Exception):
        make_request('INVALID1№;3')

def test_make_request_content():
    """HTML содержит базовые теги"""
    html = make_request('GOOGL')
    assert '<html' in html.lower()     # Есть HTML?
    assert '<div' in html.lower()      # Есть DIV'ы?
    assert len(html) > 5000            # Не слишком короткий?


#test for parsing 
def test_parse_html_rows():
    html = '<div class="fin-row">Revenue</div>'
    rows = parse_html(html)
    assert len(rows) == 1

def test_empty_html():
    rows = parse_html('')
    assert len(rows) == 0

def test_parse_html_real():
    """Реальные данные Yahoo"""
    html = make_request('MSFT')
    rows = parse_html(html)
    assert len(rows) > 5

#for matching rows

def test_right_row():
    html = make_request('MSFT')
    rows = parse_html(html)
    row = find_matching_row(rows, "Revenue")
    assert row is not None

def test_find_matching_row_not_found():
    html = make_request('MSFT')
    rows = parse_html(html)
    row = find_matching_row(rows, "НЕСУЩЕСТВУЕТ")
    assert row is None

def test_find_matching_row_case_insensitive():
    html = make_request('MSFT')
    rows = parse_html(html)
    row = find_matching_row(rows, "total revenue")  
    assert row is not None  # нашла строчку норм 

#extraction??
def test_extract_numbers():
    class FakeRow:
        def get_text(self):
            return "Revenue 100 200 300 400 500"

    row = FakeRow()
    result = extract_numbers(row)

    assert result == ['100', '200', '300', '400', '500']
