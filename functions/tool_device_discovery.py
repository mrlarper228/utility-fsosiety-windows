# -*- coding: utf-8 -*-
"""Standalone function module: tool_device_discovery"""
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

def tool_device_discovery(results):
    results.append('[+] Поиск устройств (ARP / mDNS / SSDP)')
    try:
        out = subprocess.check_output(['arp', '-a'], stderr=subprocess.DEVNULL, text=True, timeout=5)
        for line in out.splitlines():
            if line.strip():
                results.append(line.strip()[:110])
    except Exception:
        results.append('# таблица ARP недоступна')
    results.append('# запрос mDNS...')
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        msg = b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\t_services\x07_dns-sd\x04_udp\x05local\x00\x00\x0c\x00\x01'
        sock.sendto(msg, ('224.0.0.251', 5353))
        try:
            (_, addr) = sock.recvfrom(4096)
            results.append(f'[+] ответ mDNS от {addr[0]}')
        except socket.timeout:
            results.append('# нет ответов mDNS (2с)')
        sock.close()
    except Exception as e:
        results.append(f'# ошибка mDNS: {e}')
    results.append('# запрос SSDP M-SEARCH...')
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        msg = 'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\nMAN: "ssdp:discover"\r\nMX: 2\r\nST: ssdp:all\r\n\r\n'
        sock.sendto(msg.encode(), ('239.255.255.250', 1900))
        seen = set()
        while True:
            try:
                (_, addr) = sock.recvfrom(4096)
                if addr[0] not in seen:
                    seen.add(addr[0])
                    results.append(f'[+] устройство SSDP: {addr[0]}')
            except socket.timeout:
                break
        sock.close()
        if not seen:
            results.append('# нет ответов SSDP')
    except Exception as e:
        results.append(f'# ошибка SSDP: {e}')
