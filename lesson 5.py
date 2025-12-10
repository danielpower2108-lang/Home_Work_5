import requests
import inspect

help(requests)
r = requests.get('https://www.python.org')
print(r.status_code)

print(inspect.ismodule(requests))