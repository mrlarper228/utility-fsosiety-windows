# -*- coding: utf-8 -*-
"""Standalone function module: draw_settings"""
import pygame
import runtime as rt
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, draw_arrow_button, register_click_zone


def draw_settings(screen, fonts):
    (f, big, small) = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    screen.blit(big.render(ui_label('settings'), True, rt.RED_BRIGHT), (24, 48))
    options = [ui_label('theme'), ui_label('language'), ui_label('credits')]
    values = [rt.state['theme'].upper(), rt.state['language'], '']
    y = 130
    for (i, label) in enumerate(options):
        active = i == rt.state['settings_sel']
        color = rt.RED_BRIGHT if active else rt.RED_MAIN
        suffix = f' : {values[i]}' if values[i] else ''
        row_rect = pygame.Rect(36, y - 6, 460, 36)
        screen.blit(f.render(('> ' if active else '  ') + label + suffix, True, color), (40, y))
        if i == 0:
            draw_arrow_button(screen, pygame.Rect(520, y - 4, 34, 30), 'left', 'theme_prev')
            draw_arrow_button(screen, pygame.Rect(564, y - 4, 34, 30), 'right', 'theme_next')
        elif i == 1:
            draw_arrow_button(screen, pygame.Rect(520, y - 4, 34, 30), 'left', 'lang_prev')
            draw_arrow_button(screen, pygame.Rect(564, y - 4, 34, 30), 'right', 'lang_next')
        else:
            register_click_zone(row_rect, 'open_credits')
            draw_button(screen, small, pygame.Rect(520, y - 4, 120, 30), '[ENTER] OPEN', 'open_credits')
        y += 52
    draw_button(screen, small, pygame.Rect(24, rt.HEIGHT - 60, 150, 30), f"[{ui_label('back')}]", 'back_hud')
    screen.blit(small.render(ui_label('hint'), True, rt.RED_DIM), (24, rt.HEIGHT - 24))
