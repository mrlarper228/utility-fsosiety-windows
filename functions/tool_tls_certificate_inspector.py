# -*- coding: utf-8 -*-
"""Standalone function module: tool_tls_certificate_inspector"""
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

def tool_tls_certificate_inspector(target, results):
    raw = target.strip()
    (host, port) = raw.rsplit(':', 1) if ':' in raw else (raw, '443')
    try:
        p = int(port)
        if not 1 <= p <= 65535:
            raise ValueError
    except ValueError:
        results.append('# некорректный порт')
        return
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, p), timeout=5) as s:
            with ctx.wrap_socket(s, server_hostname=host) as tls:
                cert = tls.getpeercert()
                results.append(f"[+] TLS {tls.version()} | Действителен до: {cert.get('notAfter')}")
                if cert.get('subject'):
                    results.append(f"  subject: {cert.get('subject')}")
                if cert.get('issuer'):
                    results.append(f"  issuer: {cert.get('issuer')}")
                for (kind, val) in cert.get('subjectAltName', ())[:10]:
                    results.append(f'  SAN {kind}: {val}')
    except Exception as e:
        results.append(f'# сбой: {e}')
