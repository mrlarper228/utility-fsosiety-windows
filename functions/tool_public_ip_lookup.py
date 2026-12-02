# -*- coding: utf-8 -*-
"""Standalone function module: tool_public_ip_lookup"""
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

def tool_public_ip_lookup(results):
    results.append('[+] Внешний IP и метаданные сети')
    try:
        req = urllib.request.Request('https://api.ipify.org?format=json', headers={'User-Agent': 'fsosiety-mod/1.0'})
        with urllib.request.urlopen(req, timeout=6) as r:
            ip = json.loads(r.read().decode('utf-8', errors='replace')).get('ip', '')
        if not ip:
            results.append('# сервис не вернул внешний IP')
            return
        results.append(f'[+] внешний IP: {ip}')
        req2 = urllib.request.Request(f'https://ipwho.is/{urllib.parse.quote(ip)}', headers={'User-Agent': 'fsosiety-mod/1.0'})
        with urllib.request.urlopen(req2, timeout=7) as r:
            data = json.loads(r.read().decode('utf-8', errors='replace'))
        if not data.get('success', True):
            results.append(f"# метаданные: {data.get('message', 'недоступны')}")
            return
        for key in ('type', 'continent', 'country', 'region', 'city', 'connection'):
            val = data.get(key)
            if key == 'connection' and isinstance(val, dict):
                val = ', '.join((str(val.get(x, '')) for x in ('isp', 'org', 'asn') if val.get(x)))
            if val:
                results.append(f'  {key}: {val}')
    except Exception as e:
        results.append(f'# ошибка запроса: {e}')
