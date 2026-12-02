# -*- coding: utf-8 -*-
"""Standalone function module: tool_local_network_info"""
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

def tool_local_network_info(results):
    import platform
    hostname = socket.gethostname()
    results.append('[+] Информация о локальной сети')
    results.append(f'# имя хоста: {hostname}')
    results.append(f'# система: {platform.system()} {platform.release()}')
    seen = set()
    try:
        for item in socket.getaddrinfo(hostname, None, type=socket.SOCK_STREAM):
            addr = item[4][0]
            if addr not in seen:
                seen.add(addr)
                results.append(f'  адрес: {addr}')
    except OSError as e:
        results.append(f'# поиск адресов: {e}')
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as p:
            p.connect(('192.0.2.1', 80))
            results.append(f'  исходящий IPv4: {p.getsockname()[0]}')
    except Exception as e:
        results.append(f'# ошибка: {e}')
