import requests
import sys

headers = {
    'User-Agent': 'picobrowser',
}

f = open("response.html", "a")

try:
	response = requests.get(sys.argv[1], headers=headers)
	f.write(response.text)
	f.close()
	print("[+] Response wrote in file: response.html")
except:
	print("[*] Usage: python3 picobrowser.py <url>")
