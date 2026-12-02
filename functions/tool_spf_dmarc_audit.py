# -*- coding: utf-8 -*-
"""Standalone function module: tool_spf_dmarc_audit"""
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

def tool_spf_dmarc_audit(target, results):
    domain = rt.normalize_domain(target)
    try:
        import dns.resolver
        for (name, label) in ((domain, 'SPF'), (f'_dmarc.{domain}', 'DMARC')):
            try:
                ans = dns.resolver.resolve(name, 'TXT', lifetime=4)
                for r in ans:
                    results.append(f'[+] {label}: {str(r)[:180]}')
            except Exception as e:
                results.append(f'[!] {label}: {type(e).__name__}')
    except ImportError:
        results.append('# dnspython не установлен')
