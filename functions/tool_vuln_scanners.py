# -*- coding: utf-8 -*-
"""Standalone function module: tool_vuln_scanners"""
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

def tool_vuln_scanners(target_inputs, results):
    (target, mode_text, ports_input) = target_inputs
    host = target.strip()
    if '://' in host:
        host = urllib.parse.urlparse(host).hostname or host
    if ':' in host:
        host = host.split(':')[0]
    try:
        ip = socket.gethostbyname(host)
        results.append(f'[+] Сканирование {host} ({ip})')
    except Exception as e:
        results.append(f'# ошибка DNS: {e}')
        return
    max_limit = 60000
    if mode_text.strip() == '1':
        ports = []
        for p in ports_input.replace(';', ',').split(','):
            p = p.strip()
            if p.isdigit() and 1 <= int(p) <= 65535 and (int(p) not in ports):
                ports.append(int(p))
        if not ports:
            ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389, 8080]
    else:
        try:
            cnt = int(ports_input.strip())
            if cnt <= 0:
                cnt = 1000
        except ValueError:
            cnt = 1000
        if cnt > max_limit:
            results.append(f'# лимит уменьшен с {cnt} до {max_limit}')
            cnt = max_limit
        ports = list(range(1, cnt + 1))
    q = Queue()
    for p in ports:
        q.put(p)
    open_ports = []
    lock = threading.Lock()
    total = len(ports)
    checked = [0]

    def worker():
        while not q.empty():
            port = q.get()
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.2)
                if s.connect_ex((ip, port)) == 0:
                    try:
                        s.sendall(b'\r\n')
                        banner = s.recv(256).decode(errors='replace').strip().replace('\r', ' ').replace('\n', ' ')
                    except Exception:
                        banner = ''
                    with lock:
                        open_ports.append(port)
                        results.append(f'[+] {port}/tcp OPEN  {banner[:60]}')
                s.close()
            except Exception:
                pass
            with lock:
                checked[0] += 1
                if checked[0] % 250 == 0 or checked[0] == total:
                    rt.state['tool_status'] = f'Проверено портов: {checked[0]}/{total}'
            q.task_done()
    ts = [threading.Thread(target=worker, daemon=True) for _ in range(min(100, max(1, total)))]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    if not open_ports:
        results.append('# открытые порты не найдены')
    results.append(f'# готово — открытых портов: {len(open_ports)}')
