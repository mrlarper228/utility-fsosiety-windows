# -*- coding: utf-8 -*-
"""Standalone function module: update_theme_colors"""
import time
import runtime as rt
from functions.hsv_color import hsv_color


def update_theme_colors():
    if rt.state.get('theme') != 'rainbow':
        return
    hue = time.time() * 0.28 % 1.0
    rt.RED_BRIGHT = hsv_color(hue, 0.78, 1.0)
    rt.RED_MAIN = hsv_color(hue + 0.06, 0.96, 0.88)
    rt.RED_DIM = hsv_color(hue + 0.12, 0.88, 0.42)
