import requests
url = 'http://scanme.nmap.org'
print('Testing Connection...')
r = requests.get(url)
print('Server:', r.headers.get('Server'))
