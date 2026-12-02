# -*- coding: utf-8 -*-
"""Standalone function module: tool_dns_record_lookup"""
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

def tool_dns_record_lookup(target, results):
    domain = rt.normalize_domain(target)
    try:
        import dns.resolver
        for rtype in ('A', 'AAAA', 'MX', 'NS', 'TXT'):
            try:
                for a in dns.resolver.resolve(domain, rtype, lifetime=4):
                    results.append(f'  {rtype}: {str(a)[:150]}')
            except Exception:
                pass
    except ImportError:
        results.append('# dnspython не установлен')
