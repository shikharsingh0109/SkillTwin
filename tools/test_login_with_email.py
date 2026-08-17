import http.cookiejar, urllib.request, urllib.parse, re, sys
from time import time

BASE='http://127.0.0.1:8000'
REG=BASE+'/accounts/register/'
LOGIN=BASE+'/accounts/login/'

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

def get(url):
    return opener.open(url, timeout=10).read().decode('utf-8', errors='ignore')

def post(url,data,referer=None):
    headers={}
    if referer: headers['Referer']=referer
    req=urllib.request.Request(url, data=urllib.parse.urlencode(data).encode('utf-8'), headers=headers)
    return opener.open(req, timeout=10)

username=f'testuser_{int(time())}'
password='Secret123!'
email=username+'@example.com'

page=get(REG)
m=re.search(r'name=["\']csrfmiddlewaretoken["\'] value=["\']([^"\']+)["\']', page)
if not m:
    print('no csrf')
    sys.exit(2)
token=m.group(1)
post(REG, {'username':username,'email':email,'password':password,'password2':password,'csrfmiddlewaretoken':token}, referer=REG)

# now login using email in username field
page2=get(LOGIN)
m2=re.search(r'name=["\']csrfmiddlewaretoken["\'] value=["\']([^"\']+)["\']', page2)
if not m2:
    print('no csrf2')
    sys.exit(3)
t2=m2.group(1)
resp=post(LOGIN, {'username':email,'password':password,'csrfmiddlewaretoken':t2}, referer=LOGIN)
print('final', resp.geturl())
html=resp.read().decode('utf-8', errors='ignore')
if '/dashboard/' in resp.geturl() or 'dashboard' in html.lower():
    print('login with email: success')
else:
    print('login with email: failed')
    sys.exit(4)
