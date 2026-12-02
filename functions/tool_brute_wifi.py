# -*- coding: utf-8 -*-
"""Standalone function module: tool_brute_wifi"""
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

def tool_brute_wifi(params, results):
    (ssid, capture, wordlist) = params
    ssid = ssid.strip()
    capture = capture.strip()
    wordlist = wordlist.strip() or rt.WIFI_WORDLIST
    results.append('[+] Brute WiFi — проверка WPA handshake по словарю')
    results.append(f"# SSID: {ssid or '(не указан)'}")
    results.append(f"# файл захвата: {capture or '(не указан)'}")
    results.append(f'# словарь: {wordlist}')
    if not wordlist or not os.path.exists(wordlist):
        results.append('# файл словаря не найден')
        return
    if not capture or not os.path.exists(capture):
        results.append('# файл захвата (.cap / .hccapx) не найден')
        return
    if shutil.which('aircrack-ng'):
        results.append('# запуск aircrack-ng')
        cmd = ['aircrack-ng', '-w', wordlist, capture] + (['-e', ssid] if ssid else [])
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in proc.stdout:
                line = line.rstrip()
                if line.strip():
                    results.append('  ' + line[:110])
                    if len(results) > 2000:
                        results[:] = results[-1500:]
            proc.wait()
            results.append(f'# aircrack-ng завершил работу с кодом {proc.returncode}')
        except Exception as e:
            results.append(f'# ошибка: {e}')
        return
    if shutil.which('hashcat'):
        results.append('# aircrack-ng не найден, пробуем hashcat')
        out = capture + '.hccapx'
        if not os.path.exists(out) and shutil.which('cap2hccapx'):
            subprocess.run(['cap2hccapx', capture, out], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(out):
            cmd = ['hashcat', '-m', '2500', out, wordlist, '--force']
            try:
                proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                for line in proc.stdout:
                    line = line.rstrip()
                    if line.strip():
                        results.append('  ' + line[:110])
                proc.wait()
                results.append(f'# hashcat завершил работу с кодом {proc.returncode}')
            except Exception as e:
                results.append(f'# ошибка: {e}')
        else:
            results.append('# нет .hccapx; установите cap2hccapx или укажите готовый .hccapx')
        return
    results.append('# ни aircrack-ng, ни hashcat не найдены в системе')
    results.append('# потоковое чтение словаря (до 10 сек):')
    tried = 0
    start = time.time()
    try:
        with open(wordlist, 'r', errors='ignore') as f:
            for line in f:
                if not line.strip():
                    continue
                tried += 1
                if tried % 500000 == 0:
                    results.append(f'# обработано {tried:,} паролей ({time.time() - start:.1f}с)')
                if time.time() - start > 10:
                    results.append('# достигнут лимит времени (10с)')
                    break
    except Exception as e:
        results.append(f'# ошибка чтения словаря: {e}')
    results.append(f'# всего обработано паролей: {tried:,}')
