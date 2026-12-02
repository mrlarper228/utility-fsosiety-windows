# -*- coding: utf-8 -*-
"""Standalone function module: draw_utils_menu"""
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
from functions.ui_label import ui_label

def draw_utils_menu(screen, fonts):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    screen.blit(big.render('UTILITIES', True, rt.RED_BRIGHT), (20, 20))
    y = 56
    for (i, (name, desc)) in enumerate(rt.UTILITIES):
        active = i == rt.state['util_sel']
        color = rt.RED_BRIGHT if active else rt.RED_MAIN
        screen.blit(f.render(f"{('>' if active else ' ')} {name}", True, color), (20, y))
        screen.blit(small.render(f'    {desc}', True, rt.RED_DIM if not active else rt.RED_MAIN), (20, y + 16))
        y += 38
    screen.blit(small.render(f"[UP/DOWN] move   [ENTER] run   [{ui_label('back')}]", True, rt.RED_DIM), (20, rt.HEIGHT - 30))
