# -*- coding: utf-8 -*-
"""Standalone function module: draw_credits"""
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
from functions.render_rainbow_text import render_rainbow_text
from functions.ui_label import ui_label

def draw_credits(screen, fonts):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    title = big.render(ui_label('credits'), True, rt.RED_BRIGHT)
    screen.blit(title, title.get_rect(center=(rt.WIDTH // 2, 170)))
    a = f.render(ui_label('credits_line1'), True, rt.RED_BRIGHT)
    author_text = 'уёбищный программист'
    b = render_rainbow_text(f, author_text, time.time() * 0.22 % 1.0, step=0.045, sat=0.95, val=1.0)
    c = small.render(ui_label('credits_line3'), True, rt.RED_BRIGHT)
    screen.blit(a, a.get_rect(center=(rt.WIDTH // 2, 255)))
    author_rect = b.get_rect(center=(rt.WIDTH // 2, 305))
    screen.blit(b, author_rect)
    pygame.draw.line(screen, rt.RED_BRIGHT, (author_rect.left, author_rect.bottom + 3), (author_rect.right, author_rect.bottom + 3), 2)
    screen.blit(c, c.get_rect(center=(rt.WIDTH // 2, 355)))
    screen.blit(small.render(ui_label('back'), True, rt.RED_DIM), (24, rt.HEIGHT - 24))
