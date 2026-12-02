# -*- coding: utf-8 -*-
"""Standalone function module: tool_domain_dns"""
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
from functions._normalize_domain import _normalize_domain
from functions.tool_dns_record_lookup import tool_dns_record_lookup
from functions.tool_rdap_domain import tool_rdap_domain

def tool_domain_dns(target, results):
    domain = rt.normalize_domain(target)
    tool_dns_record_lookup(domain, results)
    tool_rdap_domain(domain, results)
