# -*- coding: utf-8 -*-
"""Standalone function module: tool_stress_testing"""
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

def tool_stress_testing(target, results):
    results.append(f'[+] Стресс-тест: {target}')
    url = target if '://' in target else 'http://' + target
    results.append(f'# целевой URL: {url}')
    count = 0
    errors = 0
    start = time.time()
    end = start + 8
    while time.time() < end:
        try:
            req = urllib.request.urlopen(url, timeout=3)
            req.read(64)
            count += 1
        except Exception:
            errors += 1
        if (count + errors) % 25 == 0:
            rt.state['tool_status'] = f'ok={count} err={errors} ({time.time() - start:.1f}/8.0с)'
        if count + errors >= 500:
            break
    dur = time.time() - start
    results.append(f'# длительность: {dur:.1f}с')
    results.append(f'# успешных запросов: {count}')
    results.append(f'# ошибок: {errors}')
    results.append(f'# скорость: {(count / dur if dur else 0):.1f} req/s')
