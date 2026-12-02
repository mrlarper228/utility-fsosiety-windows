# -*- coding: utf-8 -*-
"""Standalone function module: draw_util_run"""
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

def draw_util_run(screen, fonts):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    name = rt.UTILITIES[rt.state['util_sel']][0]
    screen.blit(big.render(name, True, rt.RED_BRIGHT), (20, 20))
    screen.blit(f.render('Input:', True, rt.RED_MAIN), (20, 60))
    boxr = pygame.Rect(20, 82, rt.WIDTH - 40, 28)
    pygame.draw.rect(screen, rt.RED_MAIN, boxr, 2)
    inp_surf = f.render(rt.state['util_input'] + ('|' if pygame.time.get_ticks() // 500 % 2 == 0 else ' '), True, rt.RED_BRIGHT)
    screen.blit(inp_surf, (26, 86))
    screen.blit(small.render(ui_label('input_hint'), True, rt.RED_DIM), (20, 118))
    if rt.state['util_ran']:
        screen.blit(f.render('Output:', True, rt.RED_MAIN), (20, 150))
        out = rt.state['util_output']
        y = 174
        for chunk in [out[i:i + 98] for i in range(0, len(out), 98)] or ['']:
            screen.blit(small.render(chunk, True, rt.RED_BRIGHT), (20, y))
            y += 16
