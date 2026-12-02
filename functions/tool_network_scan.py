# -*- coding: utf-8 -*-
"""Standalone function module: tool_network_scan"""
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

def tool_network_scan(target, results):
    results.append(f'[+] Сканирование подсети: {target}')
    import ipaddress
    try:
        net = ipaddress.ip_network(target, strict=False)
        hosts = list(net.hosts())[:256]
    except Exception:
        hosts = [target]
    results.append(f'# проверка {len(hosts)} хостов по портам 22/80/443/445/3389')
    open_hosts = []
    for h in hosts:
        for port in (22, 80, 443, 445, 3389):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.3)
                if s.connect_ex((str(h), port)) == 0:
                    if str(h) not in open_hosts:
                        open_hosts.append(str(h))
                        results.append(f'[+] {h}  UP  (порт {port})')
                s.close()
            except Exception:
                pass
    if not open_hosts:
        results.append('# активные хосты не найдены')
    results.append(f'# готово — активных хостов: {len(open_hosts)}')
