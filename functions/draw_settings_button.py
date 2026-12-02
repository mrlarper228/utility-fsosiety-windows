# -*- coding: utf-8 -*-
"""Standalone function module: draw_settings_button"""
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
from functions.ui_label import ui_label

def draw_settings_button(screen, font):
    rect = pygame.Rect(16, 12, 165, 30)
    pygame.draw.rect(screen, rt.RED_MAIN, rect, 2)
    label = font.render(f"[F] {ui_label('settings')}", True, rt.RED_BRIGHT)
    screen.blit(label, (rect.x + 8, rect.y + 6))
    return rect
