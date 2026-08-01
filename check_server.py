import json
import urllib.request

print('checking home...')
resp = urllib.request.urlopen('http://127.0.0.1:8000')
print('home status', resp.status)
print('home length', len(resp.read()))
print('checking tts...')
payload = json.dumps({'text': 'سلام'}).encode('utf-8')
request = urllib.request.Request('http://127.0.0.1:8000/api/tts', data=payload, headers={'Content-Type': 'application/json'})
resp = urllib.request.urlopen(request)
print('tts status', resp.status)
print('tts content-type', resp.getheader('Content-Type'))
print('tts length', len(resp.read()))
