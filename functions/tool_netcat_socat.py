# -*- coding: utf-8 -*-
"""Standalone function module: tool_netcat_socat"""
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

def tool_netcat_socat(host, results):
    results.append(f'[+] Подключение Netcat/Socat к {host}')
    (h, p) = host.rsplit(':', 1) if ':' in host else (host, '80')
    try:
        port = int(p)
        if not 1 <= port <= 65535:
            raise ValueError('порт вне диапазона 1-65535')
    except ValueError as e:
        results.append(f'# некорректный порт: {e}')
        return
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((h, port))
        results.append('[+] соединение установлено')
        s.sendall(b'GET / HTTP/1.0\r\nHost: ' + h.encode() + b'\r\n\r\n')
        data = b''
        while True:
            try:
                chunk = s.recv(4096)
                if not chunk:
                    break
                data += chunk
                if len(data) > 16384:
                    break
            except socket.timeout:
                break
        s.close()
        text = data.decode(errors='replace')
        for line in text.splitlines()[:40]:
            results.append('  ' + line[:110])
        if not text:
            results.append('# данные не получены')
    except Exception as e:
        results.append(f'# ошибка: {e}')
