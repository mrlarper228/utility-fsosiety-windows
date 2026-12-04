# -*- coding: utf-8 -*-
"""Standalone function module: tool_creds_breaches"""
import os, sys, time, math, random, string, json, base64, hashlib, colorsys, codecs
import urllib.parse, urllib.request, urllib.error, webbrowser
import socket, threading, subprocess, ssl, shutil, re, platform, ipaddress
from datetime import datetime, timezone
from collections import Counter
from queue import Queue
from concurrent.futures import ThreadPoolExecutor, as_completed
import pygame
import runtime as rt
from locales import LANGUAGES, UI_TEXT, TOOLS_I18N

def tool_creds_breaches(target, results):
    email = target.strip()
    results.append(f'[+] Проверка утечек и хэшей: {email}')
    if not email or '@' not in email:
        results.append('# введите корректный email-адрес')
        return
    hibp_key = os.getenv('HIBP_API_KEY', '')
    if hibp_key:
        try:
            req = urllib.request.Request(f'https://haveibeenpwned.com/api/v3/breachedaccount/{urllib.parse.quote(email)}', headers={'hibp-api-key': hibp_key, 'User-Agent': 'fsosiety-mod'})
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode('utf-8', errors='replace'))
                results.append(f'[+] найдено утечек: {len(data)}')
                for b in data[:20]:
                    results.append(f"  - {b.get('Name')} ({b.get('BreachDate')})")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                results.append('[+] утечек не найдено (HIBP)')
            else:
                results.append(f'# HIBP HTTP {e.code}')
        except Exception as e:
            results.append(f'# ошибка HIBP: {e}')
    else:
        results.append('# HIBP_API_KEY не задан — запрос к HIBP пропущен')
    grav = hashlib.md5(email.lower().encode('utf-8')).hexdigest()
    results.append(f'# Gravatar MD5 хэш: {grav}')

    results.append(f'  Gravatar URL: https://www.gravatar.com/{grav}')
