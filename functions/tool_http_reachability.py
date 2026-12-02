# -*- coding: utf-8 -*-
"""Standalone function module: tool_http_reachability"""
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

def tool_http_reachability(target, results):
    url = target.strip() if '://' in target else 'https://' + target.strip()
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            results.append(f'[+] HTTP {r.status} за {(time.perf_counter() - t0) * 1000:.1f} мс')
            results.append(f'# финальный URL: {r.geturl()[:180]}')
    except Exception as e:
        results.append(f'# сбой: {e}')
