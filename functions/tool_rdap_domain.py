# -*- coding: utf-8 -*-
"""Standalone function module: tool_rdap_domain"""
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

def tool_rdap_domain(target, results):
    domain = rt.normalize_domain(target)
    try:
        with urllib.request.urlopen(f'https://rdap.org/domain/{urllib.parse.quote(domain)}', timeout=10) as r:
            data = json.loads(r.read().decode('utf-8', errors='replace'))
        results.append(f'[+] Ссылка RDAP: https://rdap.org/domain/{urllib.parse.quote(domain)}')
        if data.get('handle'):
            results.append(f"# handle: {data.get('handle')}")
        for ev in data.get('events', []):
            results.append(f"  {ev.get('eventAction')}: {ev.get('eventDate')}")
        for ns in [x.get('ldhName') for x in data.get('nameservers', []) if x.get('ldhName')][:12]:
            results.append(f'  NS: {ns}')
    except Exception as e:
        results.append(f'# ошибка RDAP: {e}')
