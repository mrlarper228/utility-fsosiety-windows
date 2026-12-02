# -*- coding: utf-8 -*-
"""Standalone function module: apply_theme"""
import time
import runtime as rt
from functions.hsv_color import hsv_color


def apply_theme():
    theme_name = rt.state.get('theme', 'rainbow')
    if theme_name == 'rainbow':
        hue = time.time() * 0.28 % 1.0
        rt.RED_BRIGHT = hsv_color(hue, 0.78, 1.0)
        rt.RED_MAIN = hsv_color(hue + 0.06, 0.96, 0.88)
        rt.RED_DIM = hsv_color(hue + 0.12, 0.88, 0.42)
        return
    bright, main_col, dim_col = rt.THEMES.get(theme_name, rt.THEMES['red'])
    rt.RED_BRIGHT = bright
    rt.RED_MAIN = main_col
    rt.RED_DIM = dim_col
