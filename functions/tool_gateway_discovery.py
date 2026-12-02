# -*- coding: utf-8 -*-
"""Standalone function module: tool_gateway_discovery"""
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

def tool_gateway_discovery(results):
    import platform
    system = platform.system().lower()
    results.append('[+] Поиск шлюза по умолчанию')
    try:
        if system == 'windows':
            out = subprocess.run(['ipconfig'], capture_output=True, text=True, timeout=5).stdout
            found = [l.strip() for l in out.splitlines() if 'Gateway' in l or 'шлюз' in l.lower()]
            results.extend(found or ['# шлюз не найден в выводе ipconfig'])
        elif system == 'darwin':
            out = subprocess.run(['route', '-n', 'get', 'default'], capture_output=True, text=True, timeout=5).stdout
            found = [l.strip() for l in out.splitlines() if 'gateway:' in l]
            results.extend(found or ['# шлюз не найден'])
        else:
            found = []
            with open('/proc/net/route', encoding='utf-8') as rf:
                next(rf, None)
                for line in rf:
                    fields = line.split()
                    if len(fields) > 2 and fields[1] == '00000000':
                        gw = socket.inet_ntoa(bytes.fromhex(fields[2])[::-1])
                        found.append(f'[+] интерфейс {fields[0]} — шлюз {gw}')
            results.extend(found or ['# шлюз по умолчанию не найден'])
    except Exception as e:
        results.append(f'# ошибка: {e}')
