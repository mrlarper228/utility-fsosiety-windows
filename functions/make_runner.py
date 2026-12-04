# -*- coding: utf-8 -*-
"""Standalone function module: make_runner"""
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
from functions.tool_device_discovery import tool_device_discovery
from functions.tool_gateway_discovery import tool_gateway_discovery
from functions.tool_local_network_info import tool_local_network_info
from functions.tool_public_ip_lookup import tool_public_ip_lookup
from functions.tool_traffic_analysis import tool_traffic_analysis

def make_runner(tool_name):

    def runner(results):
        prompts = {'Network Scan': ('Целевая подсеть/IP (например, 192.168.1.0/24):', 'network_scan'), 'Nmap Audit': ('Цель и флаги (напр. 127.0.0.1 --confirm):', 'nmap_audit'), 'Stress Testing': ('Целевой URL или хост:', 'stress'), 'Netcat / Socat': ('хост:порт (например, example.com:80):', 'netcat'), 'TCP Latency Probe': ('Хост или хост:порт:', 'tcp_latency'), 'Traceroute': ('Хост или домен:', 'traceroute'), 'DNSSEC Check': ('Домен:', 'dnssec'), 'TLS Certificate Inspector': ('Хост или хост:порт:', 'tls_inspector'), 'DNS Record Lookup': ('Домен:', 'dns_records'), 'HTTP Reachability': ('URL сайта или домен:', 'http_reachability'), 'TCP Port Check': ('Хост:порт:', 'tcp_port_check'), 'Sherlock Username Search': ('Ник для поиска по соцсетям:', 'sherlock'), 'Domain / DNS / Web Infra': ('Домен:', 'domain'), 'People / Username / Social': ('Ник:', 'people'), 'Discord Lookup by ID': ('Discord User ID (17–20 цифр):', 'discord_lookup'), 'Creds & Breaches': ('Email адрес:', 'creds'), 'VirusTotal': ('URL / IP / домен:', 'virustotal'), 'Abstract Email': ('Email:', 'abstract'), 'AbuseIPDB': ('IP адрес:', 'abuseipdb'), 'URLScan': ('URL:', 'urlscan'), 'HTTP Security Headers': ('URL сайта или домен:', 'http_headers'), 'RDAP Domain Lookup': ('Домен:', 'rdap'), 'SPF / DMARC Audit': ('Домен:', 'spf_dmarc'), 'NumVerify': ('Номер телефона:', 'numverify'), 'Certificate Transparency': ('Домен:', 'certificate_transparency')}
        if tool_name in prompts:
            (p, k) = prompts[tool_name]
            rt.state['input_prompt'] = p
            rt.state['input_active'] = True
            rt.state['_pending'] = (k, results)
            return
        if tool_name == 'Device Discovery':
            tool_device_discovery(results)
            return
        if tool_name == 'Traffic Analysis':
            tool_traffic_analysis(results)
            return
        if tool_name == 'Local Network Info':
            tool_local_network_info(results)
            return
        if tool_name == 'Public IP Lookup':
            tool_public_ip_lookup(results)
            return
        if tool_name == 'Gateway Discovery':
            tool_gateway_discovery(results)
            return
        if tool_name == 'Brute WiFi':
            rt.state['multi_input'] = True
            rt.state['input_fields'] = [('SSID сети:', ''), ('Путь к файлу захвата (.cap/.hccapx):', ''), ('Путь к словарю:', rt.WIFI_WORDLIST)]
            rt.state['input_field_idx'] = 0
            rt.state['_pending'] = ('brute_wifi', results)
            return
        if tool_name == 'Vuln Scanners':
            rt.state['multi_input'] = True
            rt.state['input_fields'] = [('Целевой хост/IP:', ''), ('Режим (1 = список портов, 2 = диапазон):', '2'), ('Порты (напр. 80,443 для 1 или 1000 для 2):', '1000')]
            rt.state['input_field_idx'] = 0
            rt.state['_pending'] = ('vuln', results)
            return
        if tool_name == 'DDoS Attack':
            rt.state['multi_input'] = True
            rt.state['input_fields'] = [('Целевой URL/IP:', ''), ('Порт (напр. 80, 443, 8080):', '80'), (f'Потоки ({rt.MIN_THREADS}..{rt.MAX_THREADS}):', str(rt.threads))]
            rt.state['input_field_idx'] = 0
            rt.state['_pending'] = ('ddos', results)
            return
            return
    return runner
