# -*- coding: utf-8 -*-
"""Standalone function module: tool_traceroute"""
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

def tool_traceroute(target, results):
    import platform
    host = target.strip()
    if not host or any((c.isspace() for c in host)):
        results.append('# введите корректный хост или IP')
        return
    system = platform.system().lower()
    if system == 'windows':
        cmd = ['tracert', '-d', '-h', '12', '-w', '1000', host]
    elif shutil.which('traceroute'):
        cmd = ['traceroute', '-m', '12', '-w', '1', host]
    elif shutil.which('tracepath'):
        cmd = ['tracepath', '-m', '12', host]
    else:
        results.append('# утилита traceroute/tracepath не найдена')
        return
    results.append(f'[+] Трассировка маршрута до {host}')
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
        for line in (proc.stdout or proc.stderr).splitlines()[:20]:
            if line.strip():
                results.append(line[:110])
    except Exception as e:
        results.append(f'# ошибка: {e}')
