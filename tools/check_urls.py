import urllib.request
urls = ['http://127.0.0.1:8000/',
        'http://127.0.0.1:8000/dashboard/',
        'http://127.0.0.1:8000/accounts/login/',
        'http://127.0.0.1:8000/accounts/register/']
for u in urls:
    try:
        r = urllib.request.urlopen(u)
        body = r.read(300).decode('utf-8', errors='replace')
        print(u, '->', r.getcode())
        print(body[:300])
        print('-'*60)
    except Exception as e:
        print(u, 'ERROR', type(e).__name__, e)
        print('-'*60)
