# -*- coding: utf-8 -*-
"""Standalone function module: pick_credit_font"""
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

def pick_credit_font(size):
    preferred = ['georgia', 'timesnewroman', 'garamond', 'palatinolinotype', 'bookantiqua']
    available = pygame.font.get_fonts()
    for name in preferred:
        if name in available:
            return pygame.font.SysFont(name, size, italic=True, bold=True)
    return pygame.font.SysFont(None, size, italic=True, bold=True)
