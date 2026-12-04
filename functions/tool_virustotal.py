# -*- coding: utf-8 -*-
"""Standalone function module: tool_virustotal"""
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
from functions.get_api_key import get_api_key

def tool_virustotal(target, results):
    key = get_api_key('virustotal')
    if not key:
        results.append('# ключ API пуст — укажите virustotal в api_keys.json')
        return
    t = target.strip()
    if t.startswith('http'):
        url_id = base64.urlsafe_b64encode(t.encode()).decode().rstrip('=')
        endpoint = f'https://www.virustotal.com/api/v3/urls/{url_id}'
        gui_url = f'https://www.virustotal.com/gui/url/{url_id}'
    elif '.' in t and (not t.replace('.', '').isdigit()):
        endpoint = f'https://www.virustotal.com/api/v3/domains/{t}'
        gui_url = f'https://www.virustotal.com/gui/domain/{t}'
    else:
        endpoint = f'https://www.virustotal.com/api/v3/ip_addresses/{t}'
        gui_url = f'https://www.virustotal.com/gui/ip-address/{t}'
    req = urllib.request.Request(endpoint, headers={'x-apikey': key})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            attrs = json.loads(r.read()).get('data', {}).get('attributes', {})
            if 'reputation' in attrs:
                results.append(f"[+] репутация: {attrs.get('reputation')}")
            stats = attrs.get('last_analysis_stats', {})
            for (k, v) in stats.items():
                results.append(f'  {k}: {v}')
            results.append(f'[+] Отчёт VirusTotal: {gui_url}')
    except Exception as e:
        results.append(f'# ошибка: {e}')
