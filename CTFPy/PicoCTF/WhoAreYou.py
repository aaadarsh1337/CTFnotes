#!/usr/bin/python3

import requests
import sys

try:
    url = sys.argv[1]
except:
    print("[*] Usage: python3 " + sys.argv[0] + " http://<IP>:<PORT>/")
    sys.exit()

headers = {
    'User-agent': 'PicoBrowser',
    'Referer': url,
    'Date': '2018',
    'DNT': '1',
    'X-Forwarded-For': '31.3.152.55',
    'Accept-Language': 'sv' # sv Stands for swedish language
}

response = requests.get(url, headers = headers)
print(response.text)

# Flag: picoCTF{http_h34d3rs_v3ry_c0Ol_much_w0w_8d5d8d77}
