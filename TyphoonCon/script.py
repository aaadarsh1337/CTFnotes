#!/usr/bin/python3
import requests
import html
import sys

cookies = {
    'CGISESSID': 'b3f499d71592cad7c11973dde28b00f3',
}

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:78.0) Gecko/20100101 Firefox/78.0',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Referer': 'http://challenges.ctfd.io:30068/',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Pragma': 'no-cache',
    'Cache-Control': 'no-cache',
}

params = (
    ('print', sys.argv[1]),
#    ('debug', 'off'),
)

response = requests.get('http://challenges.ctfd.io:30068/index.php', headers=headers, params=params, cookies=cookies)
print(response.text)
