import requests
import sys

import requests

headers = {
    'User-Agent': 'picobrowser',
    'Referer': 'http://mercury.picoctf.net:46199/',
    'Date': '2018',
    'DNT': '1',
    'Accept-Language': 'sv,en;q=0.9',
    'X-Forwarded-For': '92.34.186.83'
}

response = requests.get('http://mercury.picoctf.net:46199/', headers=headers)

try:
	response = requests.get(sys.argv[1], headers=headers)
	print(response.text)
except:
	print("[*] Usage: python3 picobrowser.py <url>")
