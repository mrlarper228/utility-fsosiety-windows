# -*- coding: utf-8 -*-
"""Standalone function module: draw_tool"""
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
from functions.tool_display import tool_display
from functions.ui_label import ui_label

def draw_tool(screen, fonts, tool_name):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    (disp_name, _) = tool_display(tool_name, '')
    screen.blit(big.render(disp_name, True, rt.RED_BRIGHT), (20, 20))
    if rt.state['multi_input']:
        y = 56
        screen.blit(f.render(ui_label('multi_hint'), True, rt.RED_MAIN), (20, y))
        y += 24
        for (i, (label, val)) in enumerate(rt.state['input_fields']):
            active = i == rt.state['input_field_idx']
            col = rt.RED_BRIGHT if active else rt.RED_MAIN
            screen.blit(small.render(label, True, col), (20, y))
            y += 16
            boxr = pygame.Rect(20, y, rt.WIDTH - 40, 24)
            pygame.draw.rect(screen, rt.RED_MAIN, boxr, 2)
            disp = val + ('|' if active and pygame.time.get_ticks() // 500 % 2 == 0 else '')
            screen.blit(small.render(disp, True, rt.RED_BRIGHT if active else rt.RED_DIM), (26, y + 4))
            y += 32
        screen.blit(small.render(ui_label('multi_foot'), True, rt.RED_DIM), (20, rt.HEIGHT - 24))
        return
    if rt.state['input_active']:
        screen.blit(f.render(rt.state['input_prompt'] or 'Input:', True, rt.RED_MAIN), (20, 60))
        boxr = pygame.Rect(20, 82, rt.WIDTH - 40, 28)
        pygame.draw.rect(screen, rt.RED_MAIN, boxr, 2)
        inp_surf = f.render(rt.state['input_value'] + ('|' if pygame.time.get_ticks() // 500 % 2 == 0 else ' '), True, rt.RED_BRIGHT)
        screen.blit(inp_surf, (26, 86))
        screen.blit(small.render(ui_label('input_hint'), True, rt.RED_DIM), (20, 118))
        return
    if not rt.state['tool_done']:
        dots = '.' * (pygame.time.get_ticks() // 400 % 4)
        screen.blit(f.render(f"{ui_label('running')} {disp_name}{dots}", True, rt.RED_MAIN), (20, 60))
        if rt.state['tool_status']:
            screen.blit(small.render(rt.state['tool_status'], True, rt.RED_DIM), (20, 84))
        if tool_name == 'DDoS Attack':
            for (i, line) in enumerate(rt.state['tool_results'][-6:]):
                screen.blit(small.render(line, True, rt.RED_BRIGHT), (20, 110 + i * 16))
        return
    y = 56
    screen.blit(f.render(f"{ui_label('results')} — {disp_name}", True, rt.RED_MAIN), (20, y))
    y += 22
    lines = rt.state['tool_results']
    visible = lines[rt.state['scroll']:rt.state['scroll'] + 27]
    for line in visible:
        col = rt.RED_BRIGHT if line.startswith('[+]') or 'FOUND' in line or 'OPEN' in line or ('НАЙДЕН' in line) or ('ОТКРЫТ' in line) else rt.RED_DIM if line.startswith('#') else rt.RED_MAIN
        screen.blit(small.render(line[:122], True, col), (20, y))
        y += 15
    foot = f"[UP/DOWN] scroll   ({rt.state['scroll'] + 1}/{max(1, len(lines) - 26)})   [{ui_label('back')}]" if len(lines) > 27 else f"[{ui_label('back')}]"
    screen.blit(small.render(foot, True, rt.RED_DIM), (20, rt.HEIGHT - 18))
