# -*- coding: utf-8 -*-
"""Standalone function module: tool_tcp_port_check"""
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

def tool_tcp_port_check(target, results):
    (host, port) = target.strip().rsplit(':', 1) if ':' in target else (target.strip(), '443')
    try:
        p = int(port)
        if not 1 <= p <= 65535:
            raise ValueError
    except ValueError:
        results.append('# введите хост:порт с портом от 1 до 65535')
        return
    try:
        with socket.create_connection((host, p), timeout=3):
            results.append(f'[+] {host}:{p} OPEN')
    except Exception as e:
        results.append(f'[!] {host}:{p} CLOSED ({e})')
