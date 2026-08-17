import urllib.request, urllib.parse, http.cookiejar

BASE = 'http://127.0.0.1:8000'
paths = ['/static/img/favicon.svg','/static/css/main.css','/accounts/login/']

print('Checking static assets:')
for p in paths[:2]:
    url = BASE + p
    try:
        r = urllib.request.urlopen(url)
        print(url, '->', r.getcode(), 'len=', len(r.read()))
    except Exception as e:
        print(url, 'ERROR', e)

# Test register and login
cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# Helper to get CSRF token from page or cookie
def get_csrf_token(url):
    r = opener.open(url)
    html = r.read().decode('utf-8', errors='replace')
    # try cookie first
    for c in cj:
        if c.name == 'csrftoken':
            return c.value
    # fallback: parse hidden input
    import re
    m = re.search(r"name=[\"']csrfmiddlewaretoken[\"'] value=[\"'](?P<t>[^\"']+)[\"']", html)
    if m:
        return m.group('t')
    return None

import time
uname = f'testuser_{int(time.time())%10000}'

# Register properly with CSRF
token = get_csrf_token(BASE + '/accounts/register/')
if not token:
    print('No CSRF token found for register; aborting register test')
else:
    reg_payload = {'username':uname,'email':uname+'@example.com','password':'Testpass123','csrfmiddlewaretoken':token}
    data = urllib.parse.urlencode(reg_payload).encode()
    req = urllib.request.Request(BASE + '/accounts/register/', data=data, headers={'Referer': BASE + '/accounts/register/'})
    try:
        r = opener.open(req)
        print('Register status', r.getcode(), 'final URL', r.geturl())
    except Exception as e:
        print('Register ERROR', e)

    # Login
    token = get_csrf_token(BASE + '/accounts/login/')
    if not token:
        print('No CSRF token found for login; aborting login test')
    else:
        login_payload = {'username':uname,'password':'Testpass123','csrfmiddlewaretoken':token}
        data = urllib.parse.urlencode(login_payload).encode()
        req = urllib.request.Request(BASE + '/accounts/login/', data=data, headers={'Referer': BASE + '/accounts/login/'})
        try:
            r = opener.open(req)
            body = r.read().decode('utf-8',errors='replace')
            print('Login final URL:', r.geturl())
            print('Login status', r.getcode())
            if uname in body or '/dashboard/' in r.geturl():
                print('Login appears successful; dashboard accessible or username present.')
            else:
                print('Username not found in response; may be not logged in or redirected to login.')
        except Exception as e:
            print('Login ERROR', e)
