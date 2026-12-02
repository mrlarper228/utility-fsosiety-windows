# -*- coding: utf-8 -*-
"""Standalone function module: tool_discord_lookup_by_id"""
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

def tool_discord_lookup_by_id(target, results):
    from datetime import datetime, timezone
    uid = target.strip()
    if not uid.isascii() or not uid.isdigit() or (not 17 <= len(uid) <= 20):
        results.append('# введите корректный Discord User ID (17–20 цифр)')
        return
    sf = int(uid)
    if sf <= 0 or sf >= 2 ** 64:
        results.append('# некорректный Discord Snowflake ID')
        return
    ts_ms = (sf >> 22) + 1420070400000
    created = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc)
    worker_id = sf >> 17 & 31
    process_id = sf >> 12 & 31
    increment = sf & 4095
    default_avatar = (sf >> 22) % 6
    results.append('[+] Информация о Discord ID')
    results.append(f'  User ID: {uid}')
    results.append(f'  Создан (UTC): {created:%Y-%m-%d %H:%M:%S.%f}'[:-3] + ' UTC')
    results.append(f'  Индекс дефолтного аватара: {default_avatar}')
    results.append(f'  Snowflake worker: {worker_id}')
    results.append(f'  Snowflake process: {process_id}')
    results.append(f'  Snowflake increment: {increment}')
    results.append(f'  Ссылка: https://discord.com/users/{uid}')
