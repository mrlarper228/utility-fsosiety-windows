# -*- coding: utf-8 -*-
"""Standalone function module: tool_urlscan"""
import json
import urllib.error
import urllib.request
from functions.get_api_key import get_api_key


def tool_urlscan(target, results):
    raw = (target or '').strip()
    if not raw:
        results.append('# введите корректный URL')
        return
    url = raw if '://' in raw else 'https://' + raw
    key = get_api_key('urlscan')
    headers = {'Content-Type': 'application/json', 'User-Agent': 'fsosiety-mod/1.0'}
    if key:
        headers['API-Key'] = key
    req = urllib.request.Request(
        'https://urlscan.io/api/v1/scan/',
        data=json.dumps({'url': url, 'visibility': 'public'}).encode('utf-8'),
        headers=headers,
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode('utf-8', errors='replace'))
            results.append(f"[+] scan uuid: {data.get('uuid', 'n/a')}")
            results.append(f"[+] результат: {data.get('result') or data.get('api') or 'отправлено'}")
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='replace')[:140]
        results.append(f'# ошибка HTTP {e.code}: {body}')
    except Exception as e:
        results.append(f'# ошибка: {e}')
