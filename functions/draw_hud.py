# -*- coding: utf-8 -*-
"""Standalone function module: draw_hud"""
import time
import pygame
import runtime as rt
from functions.hsv_color import hsv_color
from functions.render_rainbow_text import render_rainbow_text
from functions.tool_display import tool_display
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, register_click_zone, draw_toast


def draw_hud(screen, fonts):
    (f, big, small) = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    draw_button(screen, small, pygame.Rect(16, 12, 155, 30), f"[F] {ui_label('settings')}", 'open_settings')
    draw_button(screen, small, pygame.Rect(180, 12, 130, 30), '[A] ALIASES', 'open_aliases')
    draw_button(screen, small, pygame.Rect(rt.WIDTH - 136, 12, 120, 30), '[ESC] QUIT', 'quit_app')

    if rt.state['theme'] == 'rainbow':
        hue = time.time() * 0.35 % 1.0
        header_surf = render_rainbow_text(big, 'fsosiety mod by mr.larper', hue, step=0.03)
    else:
        header_surf = big.render('fsosiety mod by mr.larper', True, rt.RED_BRIGHT)
    screen.blit(header_surf, header_surf.get_rect(center=(rt.WIDTH // 2 + 65, 26)))

    y = 54
    panel_w = (rt.WIDTH - 60) // 2
    panels = [(ui_label('network'), rt.NETWORK_TOOLS), (ui_label('osint'), rt.OSINT_TOOLS)]

    for (pi, (pname, tools)) in enumerate(panels):
        px = 20 + pi * (panel_w + 20)
        rect = pygame.Rect(px, y, panel_w, rt.HEIGHT - y - 82)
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
            row_rect = pygame.Rect(px + 4, ry, panel_w - 14, row_height)
            active = pi == rt.state['panel'] and i == rt.state['sel']
            if rt.state['theme'] == 'rainbow':
                row_hue = (time.time() * 0.25 + i * 0.045 + pi * 0.2) % 1.0
                color = hsv_color(row_hue, 0.55 if active else 0.9, 1.0 if active else 0.85)
            else:
                color = rt.RED_BRIGHT if active else rt.RED_MAIN
            screen.blit(f.render(f"{('>' if active else ' ')} {disp_name}", True, color), (px + 6, ry))
            screen.blit(small.render(f'    {disp_desc}', True, rt.RED_MAIN if active else rt.RED_DIM), (px + 6, ry + 17))
            register_click_zone(row_rect, 'select_tool', (pi, i))
        screen.set_clip(old_clip)

        if len(tools) > visible_rows:
            track = pygame.Rect(rect.right - 8, list_top, 3, list_bottom - list_top)
            pygame.draw.rect(screen, rt.RED_DIM, track)
            thumb_h = max(18, int(track.height * visible_rows / len(tools)))
            thumb_y = track.y + int((track.height - thumb_h) * rt.state['panel_scroll'][pi] / max(1, max_scroll))
            pygame.draw.rect(screen, rt.RED_BRIGHT if pi == rt.state['panel'] else rt.RED_MAIN, pygame.Rect(track.x, thumb_y, track.width, thumb_h))

    uy = rt.HEIGHT - 72
    draw_button(screen, small, pygame.Rect(20, uy, 610, 32), f"{('>' if rt.state['panel'] == 2 else ' ')} {ui_label('utilities')}", 'open_utils', active=(rt.state['panel'] == 2))
    draw_button(screen, small, pygame.Rect(644, uy, 170, 32), '[TAB] PANEL', 'switch_panel')
    draw_button(screen, small, pygame.Rect(828, uy, 192, 32), '[ENTER] RUN', 'run_selected', active=True)

    foot = small.render(ui_label('hud_hint'), True, rt.RED_DIM)
    screen.blit(foot, foot.get_rect(center=(rt.WIDTH // 2, rt.HEIGHT - 16)))
    draw_toast(screen, small)
