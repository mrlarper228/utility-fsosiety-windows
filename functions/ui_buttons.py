# -*- coding: utf-8 -*-
"""Interactive UI button helpers for Pygame menus."""
import time
import pygame
import runtime as rt


def clear_buttons():
    rt.state["ui_buttons"] = []


def set_toast(msg: str, duration: float = 2.5):
    rt.state["ui_toast"] = msg
    rt.state["ui_toast_until"] = time.time() + duration


def draw_toast(screen, small_font):
    msg = rt.state.get("ui_toast", "")
    if msg and time.time() < rt.state.get("ui_toast_until", 0.0):
        surf = small_font.render(msg[:110], True, rt.RED_BRIGHT)
        rect = surf.get_rect(topright=(rt.WIDTH - 20, rt.HEIGHT - 44))
        bg = rect.inflate(12, 6)
        pygame.draw.rect(screen, rt.BG_COLOR, bg)
        pygame.draw.rect(screen, rt.RED_MAIN, bg, 1)
        screen.blit(surf, rect)


def draw_button(screen, font, rect, text, action_id, payload=None, active=False):
    mpos = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mpos)
    border_col = rt.RED_BRIGHT if hovered else rt.RED_MAIN
    text_col = rt.RED_BRIGHT if (hovered or active) else rt.RED_MAIN
    pygame.draw.rect(screen, border_col, rect, 2)
    lbl = font.render(text, True, text_col)
    screen.blit(lbl, lbl.get_rect(center=rect.center))
    rt.state.setdefault("ui_buttons", []).append((rect, action_id, payload))
    return rect


def draw_arrow_button(screen, rect, direction, action_id, payload=None, active=False):
    """Draw a clean wireframe vector arrow button ('up', 'down', 'left', 'right')."""
    mpos = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mpos)
    border_col = rt.RED_BRIGHT if hovered else rt.RED_MAIN
    arrow_col = rt.RED_BRIGHT if (hovered or active) else rt.RED_MAIN
    pygame.draw.rect(screen, border_col, rect, 2)
    cx, cy = rect.centerx, rect.centery
    r = max(4, min(rect.width, rect.height) // 4)
    if direction == "up":
        pts = [(cx, cy - r), (cx - r, cy + r - 1), (cx + r, cy + r - 1)]
    elif direction == "down":
        pts = [(cx, cy + r), (cx - r, cy - r + 1), (cx + r, cy - r + 1)]
    elif direction == "left":
        pts = [(cx - r, cy), (cx + r - 1, cy - r), (cx + r - 1, cy + r)]
    else:
        pts = [(cx + r, cy), (cx - r + 1, cy - r), (cx - r + 1, cy + r)]
    pygame.draw.polygon(screen, arrow_col, pts)
    rt.state.setdefault("ui_buttons", []).append((rect, action_id, payload))
    return rect


def register_click_zone(rect, action_id, payload=None):
    rt.state.setdefault("ui_buttons", []).append((rect, action_id, payload))


def handle_button_click(pos):
    for rect, action_id, payload in reversed(rt.state.get("ui_buttons", [])):
        if rect.collidepoint(pos):
            return action_id, payload
    return None, None
