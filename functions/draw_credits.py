# -*- coding: utf-8 -*-
"""Standalone function module: draw_credits"""
import time
import pygame
import runtime as rt
from functions.render_rainbow_text import render_rainbow_text
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, register_click_zone


def draw_credits(screen, fonts):
    (f, big, small) = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    title = big.render(ui_label('credits'), True, rt.RED_BRIGHT)
    screen.blit(title, title.get_rect(center=(rt.WIDTH // 2, 170)))
    a = f.render(ui_label('credits_line1'), True, rt.RED_BRIGHT)
    author_text = 'уёбищный программист'
    b = render_rainbow_text(f, author_text, time.time() * 0.22 % 1.0, step=0.045, sat=0.95, val=1.0)
    c = small.render(ui_label('credits_line3'), True, (100, 215, 255))
    screen.blit(a, a.get_rect(center=(rt.WIDTH // 2, 255)))
    author_rect = b.get_rect(center=(rt.WIDTH // 2, 305))
    screen.blit(b, author_rect)
    pygame.draw.line(screen, rt.RED_BRIGHT, (author_rect.left, author_rect.bottom + 3), (author_rect.right, author_rect.bottom + 3), 2)
    c_rect = c.get_rect(center=(rt.WIDTH // 2, 355))
    screen.blit(c, c_rect)
    pygame.draw.line(screen, (100, 215, 255), (c_rect.left, c_rect.bottom + 2), (c_rect.right, c_rect.bottom + 2), 1)
    register_click_zone(author_rect.inflate(16, 10), 'open_url', 'https://www.tiktok.com/@eliottaldersonn')
    register_click_zone(c_rect.inflate(16, 10), 'open_url', 'https://www.tiktok.com/@eliottaldersonn')
    draw_button(screen, small, pygame.Rect(24, rt.HEIGHT - 56, 160, 32), f"[{ui_label('back')}]", 'back_settings')
