# -*- coding: utf-8 -*-
"""Standalone function module: draw_settings"""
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

def draw_settings(screen, fonts):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    screen.blit(big.render(ui_label('settings'), True, rt.RED_BRIGHT), (24, 58))
    options = [ui_label('theme'), ui_label('language'), ui_label('credits')]
    values = [rt.state['theme'].upper(), rt.state['language'], '']
    y = 130
    for (i, label) in enumerate(options):
        active = i == rt.state['settings_sel']
        color = rt.RED_BRIGHT if active else rt.RED_MAIN
        suffix = f' : {values[i]}' if values[i] else ''
        screen.blit(f.render(('> ' if active else '  ') + label + suffix, True, color), (40, y))
        y += 48
    screen.blit(small.render(ui_label('hint'), True, rt.RED_DIM), (24, rt.HEIGHT - 48))
    screen.blit(small.render(ui_label('back'), True, rt.RED_DIM), (24, rt.HEIGHT - 24))
