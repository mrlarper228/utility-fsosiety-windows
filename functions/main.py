# -*- coding: utf-8 -*-
"""Standalone function module: main"""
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
from functions.apply_theme import apply_theme
from functions.boot_intro import boot_intro
from functions.dispatch_pending import dispatch_pending
from functions.draw_credits import draw_credits
from functions.draw_hud import draw_hud
from functions.draw_settings import draw_settings
from functions.draw_tool import draw_tool
from functions.draw_util_run import draw_util_run
from functions.draw_utils_menu import draw_utils_menu
from functions.run_util import run_util
from functions.start_tool import start_tool
from functions.update_theme_colors import update_theme_colors

def main():
    pygame.init()
    screen = pygame.display.set_mode((rt.WIDTH, rt.HEIGHT))
    pygame.display.set_caption('fsosiety mod by mr.larper')
    clock = pygame.time.Clock()
    fonts = (pygame.font.SysFont('couriernew', 16, bold=True), pygame.font.SysFont('couriernew', 22, bold=True), pygame.font.SysFont('couriernew', 13))
    boot_intro(screen, clock)
    running = True
    apply_theme()
    while running:
        update_theme_colors()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if rt.state['mode'] == 'hud' and pygame.Rect(16, 12, 165, 30).collidepoint(event.pos):
                    rt.state['mode'] = 'settings'
                elif rt.state['mode'] == 'credits' and pygame.Rect(180, 282, rt.WIDTH - 360, 48).collidepoint(event.pos):
                    webbrowser.open('https://www.tiktok.com/@eliottaldersonn')
            elif event.type == pygame.KEYDOWN:
                if rt.state['mode'] == 'hud':
                    if event.key == pygame.K_f:
                        rt.state['mode'] = 'settings'
                    elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                        running = False
                    elif event.key == pygame.K_TAB:
                        rt.state['panel'] = (rt.state['panel'] + 1) % 3
                        rt.state['sel'] = 0
                    elif event.key == pygame.K_UP and rt.state['panel'] in (0, 1):
                        rt.state['sel'] = max(0, rt.state['sel'] - 1)
                    elif event.key == pygame.K_DOWN and rt.state['panel'] in (0, 1):
                        cur_list = rt.NETWORK_TOOLS if rt.state['panel'] == 0 else rt.OSINT_TOOLS
                        rt.state['sel'] = min(len(cur_list) - 1, rt.state['sel'] + 1)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        if rt.state['panel'] == 2:
                            rt.state['mode'] = 'utils_menu'
                        else:
                            cur_list = rt.NETWORK_TOOLS if rt.state['panel'] == 0 else rt.OSINT_TOOLS
                            start_tool(cur_list[rt.state['sel']][0])
                            rt.state['mode'] = 'tool'
                elif rt.state['mode'] == 'settings':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'hud'
                    elif event.key == pygame.K_UP:
                        rt.state['settings_sel'] = (rt.state['settings_sel'] - 1) % 3
                    elif event.key == pygame.K_DOWN:
                        rt.state['settings_sel'] = (rt.state['settings_sel'] + 1) % 3
                    elif event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_KP_ENTER):
                        if rt.state['settings_sel'] == 0:
                            tn = list(rt.THEMES)
                            rt.state['theme'] = tn[(tn.index(rt.state['theme']) + (-1 if event.key == pygame.K_LEFT else 1)) % len(tn)]
                            apply_theme()
                        elif rt.state['settings_sel'] == 1:
                            rt.state['language'] = LANGUAGES[(LANGUAGES.index(rt.state['language']) + (-1 if event.key == pygame.K_LEFT else 1)) % len(LANGUAGES)]
                        else:
                            rt.state['mode'] = 'credits'
                elif rt.state['mode'] == 'credits':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q, pygame.K_RETURN, pygame.K_KP_ENTER):
                        rt.state['mode'] = 'settings'
                elif rt.state['mode'] == 'tool':
                    if rt.state['multi_input']:
                        if event.key == pygame.K_ESCAPE:
                            rt.state['multi_input'] = False
                            rt.state['mode'] = 'hud'
                        elif event.key == pygame.K_TAB:
                            rt.state['input_field_idx'] = (rt.state['input_field_idx'] + 1) % len(rt.state['input_fields'])
                        elif event.key == pygame.K_RETURN:
                            if rt.state['input_field_idx'] == len(rt.state['input_fields']) - 1:
                                vals = [v for (_, v) in rt.state['input_fields']]
                                rt.state['multi_input'] = False
                                pending = rt.state['_pending']

                                def worker():
                                    try:
                                        dispatch_pending(pending[0], tuple(vals), rt.state['tool_results'])
                                    except Exception as e:
                                        rt.state['tool_results'].append(f'# ошибка: {e}')
                                    rt.state['tool_done'] = True
                                threading.Thread(target=worker, daemon=True).start()
                            else:
                                rt.state['input_field_idx'] += 1
                        elif event.key == pygame.K_BACKSPACE:
                            i = rt.state['input_field_idx']
                            rt.state['input_fields'][i] = (rt.state['input_fields'][i][0], rt.state['input_fields'][i][1][:-1])
                        elif event.unicode and event.unicode.isprintable():
                            i = rt.state['input_field_idx']
                            rt.state['input_fields'][i] = (rt.state['input_fields'][i][0], rt.state['input_fields'][i][1] + event.unicode)
                    elif rt.state['input_active']:
                        if event.key == pygame.K_ESCAPE:
                            rt.state['input_active'] = False
                            rt.state['mode'] = 'hud'
                        elif event.key == pygame.K_RETURN:
                            val = rt.state['input_value'].strip()
                            rt.state['input_active'] = False
                            pending = rt.state['_pending']

                            def worker():
                                try:
                                    dispatch_pending(pending[0], val, rt.state['tool_results'])
                                except Exception as e:
                                    rt.state['tool_results'].append(f'# ошибка: {e}')
                                rt.state['tool_done'] = True
                            threading.Thread(target=worker, daemon=True).start()
                        elif event.key == pygame.K_BACKSPACE:
                            rt.state['input_value'] = rt.state['input_value'][:-1]
                        elif event.unicode and event.unicode.isprintable():
                            rt.state['input_value'] += event.unicode
                    elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'hud'
                    elif event.key == pygame.K_UP:
                        rt.state['scroll'] = max(0, rt.state['scroll'] - 1)
                    elif event.key == pygame.K_DOWN:
                        rt.state['scroll'] = min(max(0, len(rt.state['tool_results']) - 27), rt.state['scroll'] + 1)
                elif rt.state['mode'] == 'utils_menu':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'hud'
                    elif event.key == pygame.K_UP:
                        rt.state['util_sel'] = max(0, rt.state['util_sel'] - 1)
                    elif event.key == pygame.K_DOWN:
                        rt.state['util_sel'] = min(len(rt.UTILITIES) - 1, rt.state['util_sel'] + 1)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        rt.state['util_input'] = ''
                        rt.state['util_output'] = ''
                        rt.state['util_ran'] = False
                        rt.state['mode'] = 'util_run'
                elif rt.state['mode'] == 'util_run':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'utils_menu'
                    elif event.key == pygame.K_RETURN:
                        rt.state['util_output'] = run_util(rt.UTILITIES[rt.state['util_sel']][0], rt.state['util_input'])
                        rt.state['util_ran'] = True
                    elif event.key == pygame.K_BACKSPACE:
                        rt.state['util_input'] = rt.state['util_input'][:-1]
                    elif event.unicode and event.unicode.isprintable():
                        rt.state['util_input'] += event.unicode
        if rt.state['mode'] == 'tool' and (not rt.state['input_active']) and (not rt.state['multi_input']):
            if rt.state['running_thread'] and (not rt.state['running_thread'].is_alive()) and (not rt.state['tool_done']) and (rt.state['_pending'] is None):
                rt.state['tool_done'] = True
        if rt.state['mode'] == 'hud':
            draw_hud(screen, fonts)
        elif rt.state['mode'] == 'settings':
            draw_settings(screen, fonts)
        elif rt.state['mode'] == 'credits':
            draw_credits(screen, fonts)
        elif rt.state['mode'] == 'tool':
            draw_tool(screen, fonts, rt.state['tool'])
        elif rt.state['mode'] == 'utils_menu':
            draw_utils_menu(screen, fonts)
        elif rt.state['mode'] == 'util_run':
            draw_util_run(screen, fonts)
        pygame.display.flip()
        clock.tick(rt.FPS)
    pygame.quit()
