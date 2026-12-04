# -*- coding: utf-8 -*-
"""Standalone function module: draw_utils_menu"""
import pygame
import runtime as rt
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, draw_arrow_button, register_click_zone


def draw_utils_menu(screen, fonts):
    (f, big, small) = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    screen.blit(big.render('UTILITIES', True, rt.RED_BRIGHT), (20, 18))
    draw_arrow_button(screen, pygame.Rect(rt.WIDTH - 96, 16, 32, 28), 'up', 'util_up')
    draw_arrow_button(screen, pygame.Rect(rt.WIDTH - 56, 16, 32, 28), 'down', 'util_down')
    y = 56
    mpos = pygame.mouse.get_pos()
    for (i, (name, desc)) in enumerate(rt.UTILITIES):
        active = i == rt.state['util_sel']
        row_rect = pygame.Rect(16, y - 2, rt.WIDTH - 36, 36)
        color = rt.RED_BRIGHT if active else rt.RED_MAIN
        screen.blit(f.render(f"{('>' if active else ' ')} {name}", True, color), (20, y))
        screen.blit(small.render(f'    {desc}', True, rt.RED_DIM if not active else rt.RED_MAIN), (20, y + 17))
        register_click_zone(row_rect, 'util_select', i)
        y += 38
    draw_button(screen, small, pygame.Rect(20, rt.HEIGHT - 44, 150, 30), f"[{ui_label('back')}]", 'back_hud')
    draw_button(screen, small, pygame.Rect(184, rt.HEIGHT - 44, 160, 30), '[ENTER] OPEN', 'util_open', active=True)
    screen.blit(small.render('[UP/DOWN] move   [ENTER] run', True, rt.RED_DIM), (364, rt.HEIGHT - 36))
