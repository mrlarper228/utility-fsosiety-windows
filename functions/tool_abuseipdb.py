# -*- coding: utf-8 -*-
"""Standalone function module: tool_abuseipdb"""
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

def tool_abuseipdb(target, results):
    key = get_api_key('abuseipdb')
    if not key:
        results.append('# ключ API пуст')
        return
    req = urllib.request.Request(f'https://api.abuseipdb.com/api/v2/check?ipAddress={urllib.parse.quote(target)}&maxAgeInDays=90', headers={'Key': key, 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get('data', {})
            for (k, v) in data.items():
                results.append(f'  {k}: {v}')
    except Exception as e:
        results.append(f'# ошибка: {e}')
