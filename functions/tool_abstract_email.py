# -*- coding: utf-8 -*-
"""Standalone function module: tool_abstract_email"""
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
from functions.get_api_key import get_api_key

def tool_abstract_email(target, results):
    key = get_api_key('abstract_email')
    if not key:
        results.append('# ключ API пуст')
        return
    try:
        with urllib.request.urlopen(f'https://emailvalidation.abstractapi.com/v1/?api_key={key}&email={urllib.parse.quote(target)}', timeout=8) as r:
            data = json.loads(r.read())
            for (k, v) in data.items():
                results.append(f'  {k}: {v}')
    except Exception as e:
        results.append(f'# ошибка: {e}')
