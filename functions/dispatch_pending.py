# -*- coding: utf-8 -*-
"""Standalone function module: dispatch_pending"""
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
from functions.tool_abstract_email import tool_abstract_email
from functions.tool_abuseipdb import tool_abuseipdb
from functions.tool_brute_wifi import tool_brute_wifi
from functions.tool_certificate_transparency import tool_certificate_transparency
from functions.tool_creds_breaches import tool_creds_breaches
from functions.tool_ddos import tool_ddos
from functions.tool_discord_lookup_by_id import tool_discord_lookup_by_id
from functions.tool_dns_record_lookup import tool_dns_record_lookup
from functions.tool_dnssec_check import tool_dnssec_check
from functions.tool_domain_dns import tool_domain_dns
from functions.tool_http_reachability import tool_http_reachability
from functions.tool_http_security_headers import tool_http_security_headers
from functions.tool_netcat_socat import tool_netcat_socat
from functions.tool_network_scan import tool_network_scan
from functions.tool_nmap_audit import tool_nmap_audit
from functions.tool_numverify import tool_numverify
from functions.tool_people_username import tool_people_username
from functions.tool_rdap_domain import tool_rdap_domain
from functions.tool_sherlock import tool_sherlock
from functions.tool_spf_dmarc_audit import tool_spf_dmarc_audit
from functions.tool_stress_testing import tool_stress_testing
from functions.tool_tcp_latency import tool_tcp_latency
from functions.tool_tcp_port_check import tool_tcp_port_check
from functions.tool_tls_certificate_inspector import tool_tls_certificate_inspector
from functions.tool_traceroute import tool_traceroute
from functions.tool_urlscan import tool_urlscan
from functions.tool_virustotal import tool_virustotal
from functions.tool_vuln_scanners import tool_vuln_scanners

def dispatch_pending(kind, value, results):
    mapping = {'network_scan': tool_network_scan, 'nmap_audit': tool_nmap_audit, 'stress': tool_stress_testing, 'netcat': tool_netcat_socat, 'brute_wifi': tool_brute_wifi, 'vuln': tool_vuln_scanners, 'ddos': tool_ddos, 'tcp_latency': tool_tcp_latency, 'traceroute': tool_traceroute, 'certificate_transparency': tool_certificate_transparency, 'dnssec': tool_dnssec_check, 'tls_inspector': tool_tls_certificate_inspector, 'dns_records': tool_dns_record_lookup, 'http_reachability': tool_http_reachability, 'tcp_port_check': tool_tcp_port_check, 'http_headers': tool_http_security_headers, 'rdap': tool_rdap_domain, 'spf_dmarc': tool_spf_dmarc_audit, 'domain': tool_domain_dns, 'sherlock': tool_sherlock, 'people': tool_people_username, 'discord_lookup': tool_discord_lookup_by_id, 'creds': tool_creds_breaches, 'virustotal': tool_virustotal, 'abstract': tool_abstract_email, 'abuseipdb': tool_abuseipdb, 'urlscan': tool_urlscan, 'numverify': tool_numverify}
    if kind in mapping:
        mapping[kind](value, results)
