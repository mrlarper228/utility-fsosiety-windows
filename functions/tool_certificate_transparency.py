# -*- coding: utf-8 -*-
"""Standalone function module: tool_certificate_transparency"""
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
from functions._normalize_domain import _normalize_domain

def tool_certificate_transparency(target, results):
    domain = rt.normalize_domain(target)
    try:
        with urllib.request.urlopen(f'https://crt.sh/?q=%25.{urllib.parse.quote(domain)}&output=json', timeout=12) as r:
            data = json.loads(r.read().decode('utf-8', errors='replace'))
        unique = {}
        for item in data:
            for n in item.get('name_value', '').splitlines():
                n = n.strip().lower().lstrip('*.')
                if n == domain or n.endswith('.' + domain):
                    unique[n] = item.get('not_before', '')
        results.append(f'[+] Найдено имён: {len(unique)}')
        for (n, dt) in sorted(unique.items())[:100]:
            results.append(f"  {n}  (дата: {dt or 'неизвестно'})")
    except Exception as e:
        results.append(f'# сбой: {e}')
