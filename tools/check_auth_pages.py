import urllib.request
import sys

BASE = 'http://127.0.0.1:8000'
ENDPOINTS = {
    'login': '/accounts/login/',
    'register': '/accounts/register/',
}

results = {}

for name, path in ENDPOINTS.items():
    url = BASE + path
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            code = r.getcode()
            body = r.read().decode('utf-8', errors='ignore')
            has_form = '<form' in body.lower()
            has_csrf = 'csrfmiddlewaretoken' in body.lower()
            has_username = 'name="username"' in body.lower() or "name='username'" in body.lower()
            results[name] = (True, code, has_form, has_csrf, has_username)
    except Exception as e:
        results[name] = (False, str(e), False, False, False)

ok = True
for name, res in results.items():
    if res[0]:
        print(f"{name}: reachable (HTTP {res[1]}), form={res[2]}, csrf={res[3]}, username_field={res[4]}")
        if not (res[2] and res[3] and res[4]):
            ok = False
    else:
        print(f"{name}: ERROR - {res[1]}")
        ok = False

sys.exit(0 if ok else 2)
