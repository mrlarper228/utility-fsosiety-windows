# -*- coding: utf-8 -*-
"""Standalone function module: _normalize_domain"""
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

def _normalize_domain(value):
    c = value.strip()
    if '://' in c:
        c = urllib.parse.urlparse(c).hostname or ''
    c = c.rstrip('.').lower()
    if not c or any((ch.isspace() for ch in c)):
        raise ValueError('введите корректное доменное имя')
    return c
