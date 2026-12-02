# -*- coding: utf-8 -*-
"""Standalone function module: tool_sherlock"""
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

def tool_sherlock(target, results):
    user = target.strip().lstrip('@')
    if not user or len(user) > 64 or (not re.fullmatch('[A-Za-z0-9_.-]+', user)):
        results.append('# Введите корректный ник (латиница, цифры, точка, подчёркивание, дефис)')
        return
    if shutil.which('sherlock'):
        results.append(f"[+] Найден Sherlock CLI — поиск '{user}'...")
        try:
            proc = subprocess.run(['sherlock', user, '--print-found', '--timeout', '6'], capture_output=True, text=True, timeout=60)
            for line in proc.stdout.splitlines():
                if line.strip():
                    results.append(line.strip()[:120])
            return
        except Exception as exc:
            results.append(f'# Ошибка CLI, резервный режим ({exc})')
    sites = {'GitHub': f'https://github.com/{user}', 'GitLab': f'https://gitlab.com/{user}', 'Codeberg': f'https://codeberg.org/{user}', 'Reddit': f'https://www.reddit.com/user/{user}/', 'Twitter / X': f'https://x.com/{user}', 'Instagram': f'https://www.instagram.com/{user}/', 'TikTok': f'https://www.tiktok.com/@{user}', 'YouTube': f'https://www.youtube.com/@{user}', 'Twitch': f'https://www.twitch.tv/{user}', 'Telegram': f'https://t.me/{user}', 'Steam': f'https://steamcommunity.com/id/{user}/', 'Pinterest': f'https://www.pinterest.com/{user}/', 'Medium': f'https://medium.com/@{user}', 'Dev.to': f'https://dev.to/{user}', 'Habr': f'https://habr.com/ru/users/{user}/', 'Pikabu': f'https://pikabu.ru/@{user}', 'VK': f'https://vk.com/{user}', 'SoundCloud': f'https://soundcloud.com/{user}', 'Spotify': f'https://open.spotify.com/user/{user}', 'Last.fm': f'https://www.last.fm/user/{user}', 'Behance': f'https://www.behance.net/{user}', 'Dribbble': f'https://dribbble.com/{user}', 'DeviantArt': f'https://www.deviantart.com/{user}', 'Flickr': f'https://www.flickr.com/people/{user}/', 'Vimeo': f'https://vimeo.com/{user}', 'Patreon': f'https://www.patreon.com/{user}', 'BuyMeACoffee': f'https://www.buymeacoffee.com/{user}', 'Linktree': f'https://linktr.ee/{user}', 'About.me': f'https://about.me/{user}', 'Keybase': f'https://keybase.io/{user}', 'HackerNews': f'https://news.ycombinator.com/user?id={user}', 'ProductHunt': f'https://www.producthunt.com/@{user}', 'npm': f'https://www.npmjs.com/~{user}', 'PyPI': f'https://pypi.org/user/{user}/', 'DockerHub': f'https://hub.docker.com/u/{user}', 'Replit': f'https://replit.com/@{user}', 'CodePen': f'https://codepen.io/{user}', 'Kaggle': f'https://www.kaggle.com/{user}', 'LeetCode': f'https://leetcode.com/{user}/', 'Roblox': f'https://www.roblox.com/user.aspx?username={user}', 'Chess.com': f'https://www.chess.com/member/{user}', 'Lichess': f'https://lichess.org/@/{user}', 'Pastebin': f'https://pastebin.com/u/{user}', 'Archive.org': f'https://archive.org/details/@{user}'}
    results.append(f'[+] Поиск Sherlock OSINT для: {user} ({len(sites)} площадок)')
    found_list = []

    def check_site(item):
        (name, url) = item
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36', 'Accept-Language': 'en-US,en;q=0.9'})
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                if resp.status < 400:
                    return (True, f'[+] FOUND  {name:<15} -> {url}')
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                return (False, f'    {name:<15} : доступ ограничен (HTTP {e.code})')
        except Exception:
            pass
        return (False, None)
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = [pool.submit(check_site, item) for item in sites.items()]
        done_count = 0
        for fut in as_completed(futures):
            done_count += 1
            rt.state['tool_status'] = f'Sherlock проверка: {done_count}/{len(sites)}'
            (is_found, line) = fut.result()
            if is_found and line:
                found_list.append(line)
    found_list.sort()
    results.extend(found_list)
    results.append(f'# Готово — найдено профилей: {len(found_list)} из {len(sites)}.')
