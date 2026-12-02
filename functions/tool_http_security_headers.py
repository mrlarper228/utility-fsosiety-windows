# -*- coding: utf-8 -*-
"""Standalone function module: tool_http_security_headers"""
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

def tool_http_security_headers(target, results):
    url = target.strip() if '://' in target else 'https://' + target.strip()
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            results.append(f'[+] HTTP {r.status} — {url}')
            for h in ('Strict-Transport-Security', 'Content-Security-Policy', 'X-Content-Type-Options', 'X-Frame-Options', 'Referrer-Policy', 'Permissions-Policy'):
                results.append(f"  {h}: {r.headers.get(h, 'отсутствует')}")
    except Exception as e:
        results.append(f'# сбой: {e}')
