# -*- coding: utf-8 -*-
"""Standalone function module: start_tool"""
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
from functions.make_runner import make_runner

def start_tool(tool_name):
    rt.state['tool'] = tool_name
    rt.state['tool_done'] = False
    rt.state['tool_results'] = []
    rt.state['tool_status'] = ''
    rt.state['scroll'] = 0
    rt.state['input_active'] = False
    rt.state['input_value'] = ''
    rt.state['multi_input'] = False
    rt.state['input_fields'] = []
    rt.state['input_field_idx'] = 0
    rt.state['_pending'] = None
    runner = make_runner(tool_name)

    def worker():
        try:
            runner(rt.state['tool_results'])
        except Exception as e:
            rt.state['tool_results'].append(f'# ошибка: {e}')
        if not rt.state['input_active'] and (not rt.state['multi_input']):
            rt.state['tool_done'] = True
    t = threading.Thread(target=worker, daemon=True)
    rt.state['running_thread'] = t
    t.start()
