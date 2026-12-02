# -*- coding: utf-8 -*-
"""Standalone function module: tool_display"""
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

def tool_display(name, default_desc):
    lang = rt.state['language']
    return TOOLS_I18N.get(name, {}).get(lang, (name, default_desc))
