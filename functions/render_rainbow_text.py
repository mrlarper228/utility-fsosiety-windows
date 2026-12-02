# -*- coding: utf-8 -*-
"""Standalone function module: render_rainbow_text"""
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
from functions.hsv_color import hsv_color

def render_rainbow_text(font, text, hue_offset=0.0, step=0.045, sat=0.9, val=1.0):
    glyphs = []
    total_w = 0
    max_h = 0
    for (idx, ch) in enumerate(text):
        col = hsv_color(hue_offset + idx * step, sat, val)
        surf = font.render(ch, True, col)
        glyphs.append(surf)
        total_w += surf.get_width()
        max_h = max(max_h, surf.get_height())
    out = pygame.Surface((max(1, total_w), max(1, max_h)), pygame.SRCALPHA)
    x = 0
    for surf in glyphs:
        out.blit(surf, (x, 0))
        x += surf.get_width()
    return out
