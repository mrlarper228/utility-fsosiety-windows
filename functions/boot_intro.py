# -*- coding: utf-8 -*-
"""Standalone function module: boot_intro"""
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
from functions.pick_credit_font import pick_credit_font
from functions.render_rainbow_text import render_rainbow_text

def boot_intro(screen, clock):
    RAIN_DURATION_MS = 2800
    CREDIT_HOLD_MS = 2200
    EXIT_DURATION_MS = 800
    TITLE_TEXT = 'fsosiety mod by mr.larper'
    SUBTITLE = 'уёбищный программист'
    rain_font = pygame.font.SysFont('couriernew', rt.FONT_SIZE, bold=True)
    credit_font = pick_credit_font(46)
    sub_font = pygame.font.SysFont('couriernew', 22, bold=True)
    prompt_font = pygame.font.SysFont('couriernew', 20, bold=True)
    cols = rt.WIDTH // rt.FONT_SIZE
    drops = [random.randint(-30, 0) for _ in range(cols)]
    col_hue = [random.random() for _ in range(cols)]
    col_speed = [random.uniform(0.7, 1.4) for _ in range(cols)]
    fade_surface = pygame.Surface((rt.WIDTH, rt.HEIGHT))
    fade_surface.set_alpha(34)
    fade_surface.fill(rt.BG_COLOR)
    start_ticks = pygame.time.get_ticks()
    show_credit = False
    credit_alpha = 0
    pulse_t = 0.0
    hue_shift = 0.0
    credit_start = None
    prompt_ready = False
    proceed = False
    exiting = False
    exit_start = None
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    show_credit = True
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and (not exiting):
                    show_credit = True
                    exiting = True
                    exit_start = pygame.time.get_ticks()
        elapsed = pygame.time.get_ticks() - start_ticks
        if elapsed > RAIN_DURATION_MS:
            show_credit = True
        if show_credit and credit_start is None:
            credit_start = pygame.time.get_ticks()
        hue_shift = (hue_shift + 0.0045) % 1.0
        screen.blit(fade_surface, (0, 0))
        step_chance = 0.04 if show_credit else 0.09
        speed_mult = 1.0
        if exiting:
            speed_mult = 1.0 + 3.0 * min(1.0, (pygame.time.get_ticks() - exit_start) / EXIT_DURATION_MS)
        for i in range(cols):
            x = i * rt.FONT_SIZE
            y = drops[i] * rt.FONT_SIZE
            lead_hue = (col_hue[i] + hue_shift) % 1.0
            screen.blit(rain_font.render(random.choice(rt.CHARSET), True, hsv_color(lead_hue, 0.35, 1.0)), (x, y))
            trail_hue = (col_hue[i] + hue_shift + 0.03) % 1.0
            screen.blit(rain_font.render(random.choice(rt.CHARSET), True, hsv_color(trail_hue, 0.95, 0.92)), (x, y - rt.FONT_SIZE))
            screen.blit(rain_font.render(random.choice(rt.CHARSET), True, hsv_color(trail_hue, 0.9, 0.38)), (x, y - 2 * rt.FONT_SIZE))
            if y > rt.HEIGHT and random.random() > 1 - step_chance:
                drops[i] = 0
                col_hue[i] = random.random()
            else:
                drops[i] += col_speed[i] * speed_mult
        if show_credit:
            pulse_t += 0.09
            credit_alpha = min(255, credit_alpha + 12)
            pulse = 0.5 + 0.5 * math.sin(pulse_t)
            scale_pulse = 1.0 + 0.02 * pulse
            title_surf = render_rainbow_text(credit_font, TITLE_TEXT, hue_shift * 2.0, step=0.09, sat=0.92, val=1.0)
            (w, h) = title_surf.get_size()
            title_surf = pygame.transform.smoothscale(title_surf, (max(1, int(w * scale_pulse)), max(1, int(h * scale_pulse))))
            text_rect = title_surf.get_rect(center=(rt.WIDTH // 2, rt.HEIGHT // 2 - 18))
            glow_layer = pygame.Surface((rt.WIDTH, rt.HEIGHT), pygame.SRCALPHA)
            for k in range(5):
                offset = 4 + k * 3
                glow_col = hsv_color(hue_shift * 2.0 + k * 0.08, 0.95, 0.9)
                glow_text = credit_font.render(TITLE_TEXT, True, glow_col)
                glow_text.set_alpha(max(0, 75 - k * 12))
                for (dx, dy) in [(-offset, 0), (offset, 0), (0, -offset), (0, offset)]:
                    glow_layer.blit(glow_text, text_rect.move(dx, dy), special_flags=pygame.BLEND_RGBA_ADD)
            glow_layer.set_alpha(credit_alpha)
            screen.blit(glow_layer, (0, 0))
            title_surf.set_alpha(credit_alpha)
            screen.blit(title_surf, text_rect)
            sub_surf = render_rainbow_text(sub_font, SUBTITLE, hue_shift * 2.5 + 0.3, step=0.04, sat=0.85, val=1.0)
            sub_surf.set_alpha(credit_alpha)
            screen.blit(sub_surf, sub_surf.get_rect(center=(rt.WIDTH // 2, rt.HEIGHT // 2 + 54)))
            if credit_start and pygame.time.get_ticks() - credit_start >= CREDIT_HOLD_MS:
                prompt_ready = True
            if prompt_ready and pygame.time.get_ticks() // 450 % 2 == 0:
                p_surf = render_rainbow_text(prompt_font, 'Press ENTER to continue', hue_shift * 3.0, step=0.03)
                screen.blit(p_surf, p_surf.get_rect(center=(rt.WIDTH // 2, rt.HEIGHT // 2 + 108)))
        for y in range(0, rt.HEIGHT, 4):
            pygame.draw.line(screen, (0, 0, 0, 18), (0, y), (rt.WIDTH, y))
        if exiting:
            exit_t = min(1.0, (pygame.time.get_ticks() - exit_start) / EXIT_DURATION_MS)
            ring_radius = int(exit_t * max(rt.WIDTH, rt.HEIGHT) * 0.9)
            ring_alpha = int(200 * (1.0 - exit_t))
            if ring_alpha > 0:
                ring_surf = pygame.Surface((rt.WIDTH, rt.HEIGHT), pygame.SRCALPHA)
                pygame.draw.circle(ring_surf, (*hsv_color(hue_shift * 2), ring_alpha), (rt.WIDTH // 2, rt.HEIGHT // 2), ring_radius, width=10)
                screen.blit(ring_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
            black_alpha = int(255 * exit_t ** 1.5)
            if black_alpha > 0:
                black = pygame.Surface((rt.WIDTH, rt.HEIGHT))
                black.set_alpha(black_alpha)
                black.fill((0, 0, 0))
                screen.blit(black, (0, 0))
            if exit_t >= 1.0:
                proceed = True
        pygame.display.flip()
        clock.tick(60)
        if proceed:
            break
