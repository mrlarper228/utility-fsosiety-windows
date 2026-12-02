# -*- coding: utf-8 -*-
"""Standalone function module: get_api_key"""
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

def get_api_key(name):
    if name == 'abstract_email':
        return rt.API.get('abstract_email') or rt.API.get('abstract') or ''
    return rt.API.get(name, '')
