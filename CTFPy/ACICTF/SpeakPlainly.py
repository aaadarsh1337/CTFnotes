#!/usr/bin/env python3
# url = http://challenge.acictf.com:48438
# ;iW!"T44NcWmrx]<00000000

import requests
from string import printable
url = 'http://challenge.acictf.com:48438/'
    
session = requests.Session()

block_size = 32
i = 0

def get_blocks(token):
	new = []
	for i in range(0, len(token), block_size):
		new.append(token[i:i + block_size])
	return new

def determine_block_length():
	token_length = 64
	while token_length == 64:
		global i
		i += 1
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
		print("\n".join(get_blocks(token)))
		print("=" * 32)
		if token_length != 64:
			break

known_data = list(''';iW!"T44NcWmrx]<''')
start_block_gap = 31

while True:
	try:
		data = {
			'username': "A" * (start_block_gap - len(known_data)),
			'password': 'password'
		}

		response = session.post(url + 'register', data = data)
		token = session.cookies['auth_token']
		token_length = len(token)
		blocks = get_blocks(token)
		block_should_be = blocks[1]
		print(block_should_be)

		for c in printable:
			try:
				print("Trying Character: " + "".join(known_data) + c)
				data = {
					'username': "A" * (start_block_gap - len(known_data)) + ''.join(known_data) + c,
					'password': 'password'
				}

				response = session.post(url + 'register', data = data)
				token = session.cookies['auth_token']
				token_length = len(token)
				blocks = get_blocks(token)
				if blocks[1] == block_should_be:
					print("We Got A Hit!")
					known_data.append(c)
					print("Character: " + c)
					print(blocks[1])
					break
			except:
				continue
	except:
		continue


session.close()
