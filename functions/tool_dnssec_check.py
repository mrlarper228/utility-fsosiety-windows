# -*- coding: utf-8 -*-
"""Standalone function module: tool_dnssec_check"""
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
from functions._normalize_domain import _normalize_domain

def tool_dnssec_check(target, results):
    try:
        import dns.resolver
        domain = rt.normalize_domain(target)
        for rtype in ('DNSKEY', 'DS'):
            try:
                ans = list(dns.resolver.resolve(domain, rtype, lifetime=5))
                results.append(f'[+] {rt}: записей — {len(ans)}')
                for rec in ans[:8]:
                    results.append('  ' + str(rec)[:105])
            except Exception as e:
                results.append(f'[!] {rtype}: {type(e).__name__}')
    except ImportError:
        results.append('# dnspython не установлен')
