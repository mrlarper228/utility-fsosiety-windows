# -*- coding: utf-8 -*-
"""Standalone function module: draw_tool"""
import re
import pygame
import runtime as rt
from functions.tool_display import tool_display
from functions.ui_label import ui_label
from functions.ui_buttons import clear_buttons, draw_button, draw_arrow_button, register_click_zone, draw_toast

URL_RE = re.compile(r'https?://[^\s<>"\'\]]+')
LINK_COLOR = (95, 210, 255)
LINK_HOVER = (175, 240, 255)


def _render_line_with_links(screen, small, line, x, y, base_col, mpos):
    """Render a result line, making any http(s) URLs underlined and clickable."""
    pos = 0
    cur_x = x
    for m in URL_RE.finditer(line):
        if m.start() > pos:
            prefix = line[pos:m.start()]
            surf = small.render(prefix, True, base_col)
            screen.blit(surf, (cur_x, y))
            cur_x += surf.get_width()
        url = m.group(0).rstrip('.,;)')
        tail = m.group(0)[len(url):]
        # Measure & check hover
        w, h = small.size(url)
        link_rect = pygame.Rect(cur_x, y, w, h)
        hovered = link_rect.collidepoint(mpos)
        lcol = LINK_HOVER if hovered else LINK_COLOR
        usurf = small.render(url, True, lcol)
        screen.blit(usurf, (cur_x, y))
        pygame.draw.line(screen, lcol, (cur_x, y + h - 2), (cur_x + w, y + h - 2), 1)
        rt.state.setdefault('tool_link_rects', []).append((link_rect, url))
        cur_x += w
        if tail:
            tsurf = small.render(tail, True, base_col)
            screen.blit(tsurf, (cur_x, y))
            cur_x += tsurf.get_width()
        pos = m.end()
    if pos < len(line):
        rest = line[pos:]
        surf = small.render(rest, True, base_col)
        screen.blit(surf, (cur_x, y))


def draw_tool(screen, fonts, tool_name):
    (f, big, small) = fonts
    clear_buttons()
    rt.state['tool_link_rects'] = []
    screen.fill(rt.BG_COLOR)
    (disp_name, _) = tool_display(tool_name, '')
    screen.blit(big.render(disp_name, True, rt.RED_BRIGHT), (20, 18))

    if rt.state['multi_input']:
        y = 56
        screen.blit(f.render(ui_label('multi_hint'), True, rt.RED_MAIN), (20, y))
        y += 26
        for (i, (label, val)) in enumerate(rt.state['input_fields']):
            active = i == rt.state['input_field_idx']
            col = rt.RED_BRIGHT if active else rt.RED_MAIN
            screen.blit(small.render(label, True, col), (20, y))
            y += 18
            boxr = pygame.Rect(20, y, rt.WIDTH - 40, 26)
            pygame.draw.rect(screen, rt.RED_BRIGHT if active else rt.RED_MAIN, boxr, 2)
            disp = val[-90:] + ('|' if active and pygame.time.get_ticks() // 500 % 2 == 0 else '')
            screen.blit(small.render(disp, True, rt.RED_BRIGHT if active else rt.RED_DIM), (26, y + 5))
            register_click_zone(boxr, 'tool_focus_field', i)
            y += 36

        by = rt.HEIGHT - 76
        draw_arrow_button(screen, pygame.Rect(20, by, 32, 30), 'up', 'tool_hist_prev')
        draw_arrow_button(screen, pygame.Rect(58, by, 32, 30), 'down', 'tool_hist_next')
        draw_button(screen, small, pygame.Rect(102, by, 130, 30), '[CTRL+V] PASTE', 'tool_paste')
        draw_button(screen, small, pygame.Rect(242, by, 130, 30), '[CTRL+C] COPY', 'tool_copy_input')
        draw_button(screen, small, pygame.Rect(382, by, 120, 30), '[TAB] NEXT', 'tool_next_field')
        draw_button(screen, small, pygame.Rect(512, by, 140, 30), '[ENTER] RUN', 'tool_submit_multi', active=True)
        draw_button(screen, small, pygame.Rect(662, by, 140, 30), f"[{ui_label('back')}]", 'back_hud')
        screen.blit(small.render(ui_label('multi_foot'), True, rt.RED_DIM), (20, rt.HEIGHT - 24))
        draw_toast(screen, small)
        return

    if rt.state['input_active']:
        screen.blit(f.render(rt.state['input_prompt'] or 'Input:', True, rt.RED_MAIN), (20, 60))
        boxr = pygame.Rect(20, 84, rt.WIDTH - 40, 30)
        pygame.draw.rect(screen, rt.RED_BRIGHT, boxr, 2)
        inp_surf = f.render(rt.state['input_value'][-85:] + ('|' if pygame.time.get_ticks() // 500 % 2 == 0 else ' '), True, rt.RED_BRIGHT)
        screen.blit(inp_surf, (26, 89))

        draw_arrow_button(screen, pygame.Rect(20, 124, 32, 30), 'up', 'tool_hist_prev')
        draw_arrow_button(screen, pygame.Rect(58, 124, 32, 30), 'down', 'tool_hist_next')
        draw_button(screen, small, pygame.Rect(102, 124, 130, 30), '[CTRL+V] PASTE', 'tool_paste')
        draw_button(screen, small, pygame.Rect(242, 124, 130, 30), '[CTRL+C] COPY', 'tool_copy_input')
        draw_button(screen, small, pygame.Rect(382, 124, 140, 30), '[ENTER] RUN', 'tool_submit_single', active=True)
        draw_button(screen, small, pygame.Rect(532, 124, 140, 30), f"[{ui_label('back')}]", 'back_hud')

        screen.blit(small.render(ui_label('input_hint'), True, rt.RED_DIM), (20, 166))
        draw_toast(screen, small)
        return

    if not rt.state['tool_done']:
        dots = '.' * (pygame.time.get_ticks() // 400 % 4)
        screen.blit(f.render(f"{ui_label('running')} {disp_name}{dots}", True, rt.RED_MAIN), (20, 60))
        if rt.state['tool_status']:
            screen.blit(small.render(rt.state['tool_status'], True, rt.RED_DIM), (20, 84))
        if tool_name == 'DDoS Attack':
            for (i, line) in enumerate(rt.state['tool_results'][-6:]):
                screen.blit(small.render(line, True, rt.RED_BRIGHT), (20, 110 + i * 16))
        draw_button(screen, small, pygame.Rect(20, rt.HEIGHT - 48, 140, 30), f"[{ui_label('back')}]", 'back_hud')
        return

    y = 54
    screen.blit(f.render(f"{ui_label('results')} — {disp_name}", True, rt.RED_MAIN), (20, y))
    y += 24
    lines = rt.state['tool_results']
    visible_rows = 30
    max_scroll = max(0, len(lines) - visible_rows)
    rt.state['scroll'] = max(0, min(max_scroll, rt.state['scroll']))
    visible = lines[rt.state['scroll']:rt.state['scroll'] + visible_rows]

    mpos = pygame.mouse.get_pos()
    old_clip = screen.get_clip()
    screen.set_clip(pygame.Rect(16, y - 2, rt.WIDTH - 32, visible_rows * 17 + 4))
    for line in visible:
        col = rt.RED_BRIGHT if line.startswith('[+]') or 'FOUND' in line or 'OPEN' in line or ('НАЙДЕН' in line) or ('ОТКРЫТ' in line) else rt.RED_DIM if line.startswith('#') else rt.RED_MAIN
        if URL_RE.search(line):
            _render_line_with_links(screen, small, line, 20, y, col, mpos)
        else:
            screen.blit(small.render(line[:126], True, col), (20, y))
        y += 17
    screen.set_clip(old_clip)

    # Bottom controls: arrows, copy, back
    by = rt.HEIGHT - 44
    draw_arrow_button(screen, pygame.Rect(20, by, 32, 30), 'up', 'tool_scroll_up')
    draw_arrow_button(screen, pygame.Rect(58, by, 32, 30), 'down', 'tool_scroll_down')
    draw_button(screen, small, pygame.Rect(102, by, 150, 30), '[CTRL+C] COPY ALL', 'tool_copy_results')
    draw_button(screen, small, pygame.Rect(264, by, 150, 30), f"[{ui_label('back')}]", 'back_hud')

    page_info = f"({rt.state['scroll'] + 1}/{max(1, max_scroll + 1)})" if len(lines) > visible_rows else ""
    hint_txt = f"[UP/DOWN] scroll {page_info}   Click blue links to open"
    screen.blit(small.render(hint_txt, True, rt.RED_DIM), (430, rt.HEIGHT - 35))
    draw_toast(screen, small)
