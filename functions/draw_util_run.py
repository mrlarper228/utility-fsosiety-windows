# -*- coding: utf-8 -*-
"""Standalone function module: draw_util_run"""
import pygame
import runtime as rt
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, draw_arrow_button, draw_toast


def draw_util_run(screen, fonts):
    (f, big, small) = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    name = rt.UTILITIES[rt.state['util_sel']][0]
    screen.blit(big.render(name, True, rt.RED_BRIGHT), (20, 20))
    screen.blit(f.render('Input:', True, rt.RED_MAIN), (20, 60))
    boxr = pygame.Rect(20, 82, rt.WIDTH - 40, 28)
    pygame.draw.rect(screen, rt.RED_MAIN, boxr, 2)
    inp_surf = f.render(rt.state['util_input'][-85:] + ('|' if pygame.time.get_ticks() // 500 % 2 == 0 else ' '), True, rt.RED_BRIGHT)
    screen.blit(inp_surf, (26, 86))

    # Action buttons
    draw_arrow_button(screen, pygame.Rect(20, 118, 32, 28), 'up', 'util_hist_prev')
    draw_arrow_button(screen, pygame.Rect(58, 118, 32, 28), 'down', 'util_hist_next')
    draw_button(screen, small, pygame.Rect(102, 118, 130, 28), '[CTRL+V] PASTE', 'util_paste')
    draw_button(screen, small, pygame.Rect(242, 118, 130, 28), '[CTRL+C] COPY', 'util_copy')
    draw_button(screen, small, pygame.Rect(382, 118, 140, 28), '[ENTER] RUN', 'util_exec', active=True)
    draw_button(screen, small, pygame.Rect(532, 118, 140, 28), f"[{ui_label('back')}]", 'back_utils')

    screen.blit(small.render(ui_label('input_hint'), True, rt.RED_DIM), (20, 154))
    if rt.state['util_ran']:
        screen.blit(f.render('Output:', True, rt.RED_MAIN), (20, 184))
        out = rt.state['util_output']
        y = 208
        for chunk in [out[i:i + 98] for i in range(0, len(out), 98)] or ['']:
            screen.blit(small.render(chunk, True, rt.RED_BRIGHT), (20, y))
            y += 16
    draw_toast(screen, small)
