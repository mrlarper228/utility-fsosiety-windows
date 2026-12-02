# -*- coding: utf-8 -*-
"""Standalone function module: draw_hud"""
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
from functions.draw_settings_button import draw_settings_button
from functions.hsv_color import hsv_color
from functions.render_rainbow_text import render_rainbow_text
from functions.tool_display import tool_display
from functions.ui_label import ui_label

def draw_hud(screen, fonts):
    (f, big, small) = fonts
    screen.fill(rt.BG_COLOR)
    draw_settings_button(screen, f)
    if rt.state['theme'] == 'rainbow':
        hue = time.time() * 0.35 % 1.0
        header_surf = render_rainbow_text(big, 'fsosiety mod by mr.larper', hue, step=0.03)
    else:
        header_surf = big.render('fsosiety mod by mr.larper', True, rt.RED_BRIGHT)
    screen.blit(header_surf, header_surf.get_rect(center=(rt.WIDTH // 2 + 60, 26)))
    y = 54
    panel_w = (rt.WIDTH - 60) // 2
    panels = [(ui_label('network'), rt.NETWORK_TOOLS), (ui_label('osint'), rt.OSINT_TOOLS)]
    for (pi, (pname, tools)) in enumerate(panels):
        px = 20 + pi * (panel_w + 20)
        rect = pygame.Rect(px, y, panel_w, rt.HEIGHT - y - 72)
        border_col = hsv_color((time.time() * 0.3 + pi * 0.35) % 1.0, 0.9, 0.95) if rt.state['theme'] == 'rainbow' else rt.RED_MAIN
        pygame.draw.rect(screen, border_col, rect, 2)
        screen.blit(f.render(f'[ {pname} ]', True, rt.RED_BRIGHT), (px + 10, y + 6))
        list_top = y + 32
        list_bottom = rect.bottom - 8
        row_height = 38
        visible_rows = max(1, (list_bottom - list_top) // row_height)
        max_scroll = max(0, len(tools) - visible_rows)
        if pi == rt.state['panel']:
            if rt.state['sel'] < rt.state['panel_scroll'][pi]:
                rt.state['panel_scroll'][pi] = rt.state['sel']
            elif rt.state['sel'] >= rt.state['panel_scroll'][pi] + visible_rows:
                rt.state['panel_scroll'][pi] = rt.state['sel'] - visible_rows + 1
        rt.state['panel_scroll'][pi] = max(0, min(max_scroll, rt.state['panel_scroll'][pi]))
        old_clip = screen.get_clip()
        screen.set_clip(pygame.Rect(px + 3, list_top, panel_w - 8, list_bottom - list_top))
        first = rt.state['panel_scroll'][pi]
        last = min(len(tools), first + visible_rows)
        for i in range(first, last):
            (raw_name, raw_desc) = tools[i]
            (disp_name, disp_desc) = tool_display(raw_name, raw_desc)
            ry = list_top + (i - first) * row_height
            active = pi == rt.state['panel'] and i == rt.state['sel']
            if rt.state['theme'] == 'rainbow':
                row_hue = (time.time() * 0.25 + i * 0.045 + pi * 0.2) % 1.0
                color = hsv_color(row_hue, 0.55 if active else 0.9, 1.0 if active else 0.85)
            else:
                color = rt.RED_BRIGHT if active else rt.RED_MAIN
            screen.blit(f.render(f"{('>' if active else ' ')} {disp_name}", True, color), (px + 6, ry))
            screen.blit(small.render(f'    {disp_desc}', True, rt.RED_MAIN if active else rt.RED_DIM), (px + 6, ry + 17))
        screen.set_clip(old_clip)
        if len(tools) > visible_rows:
            track = pygame.Rect(rect.right - 8, list_top, 3, list_bottom - list_top)
            pygame.draw.rect(screen, rt.RED_DIM, track)
            thumb_h = max(18, int(track.height * visible_rows / len(tools)))
            thumb_y = track.y + int((track.height - thumb_h) * rt.state['panel_scroll'][pi] / max(1, max_scroll))
            pygame.draw.rect(screen, rt.RED_BRIGHT if pi == rt.state['panel'] else rt.RED_MAIN, pygame.Rect(track.x, thumb_y, track.width, thumb_h))
    uy = rt.HEIGHT - 62
    uc = rt.RED_BRIGHT if rt.state['panel'] == 2 else rt.RED_MAIN
    screen.blit(f.render(f"{('>' if rt.state['panel'] == 2 else ' ')} {ui_label('utilities')}", True, uc), (20, uy))
    foot = small.render(ui_label('hud_hint'), True, rt.RED_DIM)
    screen.blit(foot, foot.get_rect(center=(rt.WIDTH // 2, rt.HEIGHT - 16)))
