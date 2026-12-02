# -*- coding: utf-8 -*-
"""Standalone function module: tool_tcp_latency"""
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

def tool_tcp_latency(target, results):
    raw = target.strip()
    (host, port_text) = raw.rsplit(':', 1) if ':' in raw else (raw, '443')
    try:
        port = int(port_text)
        if not 1 <= port <= 65535:
            raise ValueError('порт должен быть от 1 до 65535')
    except ValueError as e:
        results.append(f'# некорректный порт: {e}')
        return
    results.append(f'[+] Замер TCP-задержки: {host}:{port}')
    started = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=4):
            elapsed = (time.perf_counter() - started) * 1000
        results.append(f'[+] {host}:{port} рукопожатие: {elapsed:.1f} мс')
    except Exception as e:
        results.append(f'# сбой подключения: {e}')
