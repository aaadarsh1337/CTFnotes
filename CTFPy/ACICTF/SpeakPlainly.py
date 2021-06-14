#!/usr/bin/env python3
# url = http://challenge.acictf.com:48438

import requests
url = 'http://challenge.acictf.com:48438/'
    
session = requests.Session()

token_length = 64

while token_length == 64:
    for i in range(20):
        username = "A" * i
        username_length = len(username)
        data = {
            'username': username,
            'password': 'password'
        }

        response = session.post(url + 'register', data = data)
        token = session.cookies['auth_token']
        token_length = len(token)
        print("Username length: {} yeilds token length: {}".format(username_length, token_length))
        if token_length != 64:
            break


session.close()
