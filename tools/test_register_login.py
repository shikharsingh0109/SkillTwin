import sys
import re
import http.cookiejar
import urllib.request
import urllib.parse
from time import time

BASE = 'http://127.0.0.1:8000'
REGISTER = BASE + '/accounts/register/'
LOGIN = BASE + '/accounts/login/'
USER_AGENT = 'SkillTwin-Test/1.0'

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
opener.addheaders = [('User-Agent', USER_AGENT)]

def get(url):
    resp = opener.open(url, timeout=10)
    return resp.read().decode('utf-8', errors='ignore')

def post(url, data, referer=None):
    headers = {}
    if referer:
        headers['Referer'] = referer
    data_enc = urllib.parse.urlencode(data).encode('utf-8')
    req = urllib.request.Request(url, data=data_enc, headers=headers)
    resp = opener.open(req, timeout=10)
    return resp

def get_csrf(html):
    # try cookie
    for c in cj:
        if c.name == 'csrftoken':
            return c.value
    m = re.search(r'name=["\']csrfmiddlewaretoken["\'] value=["\']([^"\']+)["\']', html)
    return m.group(1) if m else None


username = f'testuser_{int(time())}'
password = 'TestPass123!'
email = username + '@example.com'

try:
    page = get(REGISTER)
    token = get_csrf(page)
    if not token:
        print('ERROR: no csrf token on register page')
        sys.exit(2)

    data = {
        'username': username,
        'email': email,
        'password': password,
        'password2': password,
        'csrfmiddlewaretoken': token,
    }
    resp = post(REGISTER, data, referer=REGISTER)
    # follow-up GET to login page to detect message
    login_page = get(LOGIN)
    if 'Account created successfully' in login_page or 'Account created successfully' in resp.read().decode('utf-8', errors='ignore'):
        print('REGISTER: success message detected')
    else:
        print('REGISTER: uploaded, checking redirect/state')

    # login
    page2 = get(LOGIN)
    token2 = get_csrf(page2)
    if not token2:
        print('ERROR: no csrf token on login page')
        sys.exit(4)
    data2 = {
        'username': username,
        'password': password,
        'csrfmiddlewaretoken': token2,
    }
    resp2 = post(LOGIN, data2, referer=LOGIN)
    final = resp2.geturl()
    print('LOGIN: final URL ->', final)
    if '/dashboard/' in final or 'dashboard' in resp2.read().decode('utf-8', errors='ignore').lower():
        print('LOGIN: success — reached dashboard')
        sys.exit(0)
    else:
        print('LOGIN: may have failed; final URL', final)
        sys.exit(6)

except Exception as e:
    print('ERROR', e)
    sys.exit(1)
