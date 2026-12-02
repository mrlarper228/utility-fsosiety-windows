# -*- coding: utf-8 -*-
"""Standalone function module: run_util"""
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

def run_util(name, inp):
    try:
        if name == 'Base64 Encode':
            return base64.b64encode(inp.encode()).decode()
        if name == 'Base64 Decode':
            return base64.b64decode(inp.encode(), validate=True).decode(errors='replace')
        if name == 'Base32 Encode':
            return base64.b32encode(inp.encode()).decode()
        if name == 'Base32 Decode':
            return base64.b32decode(inp.encode()).decode(errors='replace')
        if name == 'Hex Encode':
            return inp.encode().hex()
        if name == 'Hex Decode':
            return bytes.fromhex(inp.strip()).decode(errors='replace')
        if name == 'URL Encode':
            return urllib.parse.quote(inp)
        if name == 'URL Decode':
            return urllib.parse.unquote(inp)
        if name == 'MD5 Hash':
            return hashlib.md5(inp.encode()).hexdigest()
        if name == 'SHA256 Hash':
            return hashlib.sha256(inp.encode()).hexdigest()
        if name == 'ROT13':
            import codecs
            return codecs.encode(inp, 'rot13')
        if name == 'Reverse String':
            return inp[::-1]
        if name == 'Password Strength':
            score = sum([len(inp) >= 8, len(inp) >= 12, any((c.isdigit() for c in inp)), any((c.isupper() for c in inp)), any((c.islower() for c in inp)), any((not c.isalnum() for c in inp))])
            labels = ['очень слабый', 'слабый', 'средний', 'хороший', 'надёжный', 'очень надёжный']
            return f'оценка {score}/6 — {labels[min(score, 5)]}'
        if name == 'Char / Word Count':
            return f'символов={len(inp)}  слов={len(inp.split())}  строк={inp.count(chr(10)) + (1 if inp else 0)}'
    except Exception as e:
        return f'ошибка: {e}'
    return ''
