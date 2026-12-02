# -*- coding: utf-8 -*-
"""Standalone function module: tool_traffic_analysis"""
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

def tool_traffic_analysis(results):
    results.append('[+] Анализ трафика')
    try:
        import scapy.all as scapy
        from collections import Counter
        rt.state['tool_status'] = 'Захват пакетов (до 60 шт. / 8 сек)...'
        pkts = scapy.sniff(count=60, timeout=8, store=True)
        results.append(f'# захвачено пакетов: {len(pkts)}')
        protos = Counter()
        for p in pkts:
            if p.haslayer(scapy.TCP):
                protos['TCP'] += 1
            elif p.haslayer(scapy.UDP):
                protos['UDP'] += 1
            elif p.haslayer(scapy.ICMP):
                protos['ICMP'] += 1
            else:
                protos['OTHER'] += 1
        for (k, v) in protos.items():
            results.append(f'  {k}: {v}')
        talkers = Counter()
        for p in pkts:
            if p.haslayer(scapy.IP):
                talkers[p[scapy.IP].src] += 1
        if talkers:
            results.append('# активные источники (top talkers):')
            for (ip, c) in talkers.most_common(10):
                results.append(f'  {ip}: {c}')
    except ImportError:
        results.append('# библиотека scapy не установлена — pip install scapy')
    except Exception as e:
        results.append(f'# ошибка: {e}')
