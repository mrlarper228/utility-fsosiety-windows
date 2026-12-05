# -*- coding: utf-8 -*-
import os
import sys
import json
import string
import urllib.parse
from locales import LANGUAGES, UI_TEXT, TOOLS_I18N

BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.dirname(os.path.abspath(sys.executable)) if getattr(sys, "frozen", False) else os.path.dirname(os.path.abspath(__file__))

WIDTH, HEIGHT = 1040, 680
FONT_SIZE = 20
FPS = 30
BG_COLOR = (4, 2, 10)
RED_BRIGHT = (255, 70, 90)
RED_MAIN = (255, 0, 51)
RED_DIM = (90, 0, 20)
WHITE = (255, 255, 255)

MIN_THREADS = 50
MAX_THREADS = 50000
threads = 50000


def set_threads(value) -> int:
    global threads
    try:
        val = int(str(value).strip())
    except (ValueError, TypeError):
        raise ValueError(f"Потоки должны быть числом от {MIN_THREADS} до {MAX_THREADS}")
    if val < MIN_THREADS or val > MAX_THREADS:
        raise ValueError(f"Допустимый диапазон потоков: {MIN_THREADS}..{MAX_THREADS}")
    threads = val
    state["dos_threads"] = val
    return threads


_ext_api = os.path.join(DATA_DIR, "api_keys.json")
API_FILE = _ext_api if os.path.isfile(_ext_api) else os.path.join(BASE_DIR, "api_keys.json")
HISTORY_FILE = os.path.join(DATA_DIR, "command_history.json")
ALIASES_FILE = os.path.join(DATA_DIR, "aliases.json")
PREFS_FILE = os.path.join(DATA_DIR, "user_prefs.json")

API = {
    "virustotal": os.getenv("VT_API_KEY", ""),
    "abstract_email": os.getenv("ABSTRACT_API_KEY", ""),
    "abuseipdb": os.getenv("ABUSEIPDB_API_KEY", ""),
    "urlscan": os.getenv("URLSCAN_API_KEY", ""),
    "numverify": os.getenv("NUMVERIFY_API_KEY", ""),
}


def _load_api_keys_from_file() -> None:
    if not os.path.isfile(API_FILE):
        return
    try:
        with open(API_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return
    if not isinstance(data, dict):
        return
    for src_key, dst_key in {
        "virustotal": "virustotal",
        "abstract": "abstract_email",
        "abstract_email": "abstract_email",
        "abuseipdb": "abuseipdb",
        "urlscan": "urlscan",
        "numverify": "numverify",
    }.items():
        val = data.get(src_key)
        if isinstance(val, str) and val.strip() and not API.get(dst_key):
            API[dst_key] = val.strip()


_load_api_keys_from_file()
WIFI_WORDLIST = os.path.join(BASE_DIR, "BIG-WPA-LIST-2")

THEMES = {
    "rainbow": ((255, 70, 90), (255, 0, 51), (90, 0, 20)),
    "red": ((255, 70, 90), (255, 0, 51), (90, 0, 20)),
    "blue": ((90, 190, 255), (0, 115, 255), (0, 35, 90)),
    "green": ((100, 255, 150), (0, 190, 85), (0, 65, 30)),
    "yellow": ((255, 235, 100), (245, 190, 0), (100, 75, 0)),
}

CHARSET = "日ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ" + string.ascii_uppercase + string.digits + "#$%&*<>/\\"

NETWORK_TOOLS = [
    ("Network Scan", "scan subnet hosts"),
    ("Nmap Audit", "authorized Nmap host & port audit"),
    ("Device Discovery", "ARP / mDNS / SSDP sweep"),
    ("Traffic Analysis", "sniff & parse packets"),
    ("Stress Testing", "controlled load / rate probe"),
    ("Netcat / Socat", "raw TCP/UDP relay & listener"),
    ("Brute WiFi", "WPA handshake dictionary check"),
    ("Vuln Scanners", "service & CVE probing"),
    ("Local Network Info", "local IP and hostname details"),
    ("TCP Latency Probe", "single-connection response timing"),
    ("Traceroute", "trace the route to a host"),
    ("Gateway Discovery", "show the system default gateway"),
    ("DoS", "TCP connection load generator"),
    ("Public IP Lookup", "public egress IP and ASN metadata"),
    ("DNS Record Lookup", "resolve A, AAAA, MX, NS and TXT records"),
    ("HTTP Reachability", "check HTTP status, redirects and response time"),
    ("TCP Port Check", "check one TCP port on a host"),
]

OSINT_TOOLS = [
    ("Sherlock Username Search", "search username across 40+ social networks"),
    ("Domain / DNS / Web Infra", "WHOIS, DNS, subdomains, tech"),
    ("People / Username / Social", "handle & profile correlation"),
    ("Discord Lookup by ID", "Discord snowflake / account creation info"),
    ("Creds & Breaches", "leaked credential lookup"),
    ("VirusTotal", "file / URL / hash reputation"),
    ("Abstract Email", "email validation & risk"),
    ("AbuseIPDB", "IP reputation & reports"),
    ("URLScan", "webpage scan & screenshot"),
    ("NumVerify", "phone number validation"),
    ("HTTP Security Headers", "audit common browser security headers"),
    ("RDAP Domain Lookup", "domain registration metadata"),
    ("SPF / DMARC Audit", "email-domain anti-spoofing records"),
    ("DNSSEC Check", "inspect DNSSEC DNSKEY and DS records"),
    ("TLS Certificate Inspector", "inspect a host TLS certificate"),
    ("Certificate Transparency", "search public TLS certificate records"),
]

UTILITIES = [
    ("Base64 Encode", "text -> base64"),
    ("Base64 Decode", "base64 -> text"),
    ("Base32 Encode", "text -> base32"),
    ("Base32 Decode", "base32 -> text"),
    ("Hex Encode", "text -> hex"),
    ("Hex Decode", "hex -> text"),
    ("URL Encode", "text -> url-encoded"),
    ("URL Decode", "url-encoded -> text"),
    ("MD5 Hash", "text -> md5"),
    ("SHA256 Hash", "text -> sha256"),
    ("ROT13", "rotate 13"),
    ("Reverse String", "reverse text"),
    ("Password Strength", "score a password"),
    ("Char / Word Count", "count chars/words/lines"),
]

state = {
    "mode": "hud",
    "tool": None,
    "util_sel": 0,
    "tool_start": 0,
    "tool_done": False,
    "tool_results": [],
    "tool_status": "",
    "util_input": "",
    "util_output": "",
    "util_ran": False,
    "panel": 0,
    "sel": 0,
    "scroll": 0,
    "running_thread": None,
    "input_prompt": None,
    "input_value": "",
    "input_active": False,
    "input_fields": [],
    "input_field_idx": 0,
    "multi_input": False,
    "_pending": None,
    "theme": "rainbow",
    "language": "Русский",
    "settings_sel": 0,
    "panel_scroll": [0, 0],
    "dos_threads": threads,
    "cmd_history": [],
    "cmd_history_by_tool": {},
    "history_idx": -1,
    "history_draft": "",
    "aliases": {},
    "alias_sel": 0,
    "alias_mode": "list",
    "alias_tmp_name": "",
    "alias_tmp_cmd": "",
    "alias_msg": "",
    "last_tool_inputs": {},
    "ui_buttons": [],
    "tool_link_rects": [],
    "ui_toast": "",
    "ui_toast_until": 0.0,
}


def normalize_domain(value: str) -> str:
    c = value.strip()
    if "://" in c:
        c = urllib.parse.urlparse(c).hostname or ""
    c = c.rstrip(".").lower()
    if not c or any(ch.isspace() for ch in c):
        raise ValueError("введите корректное доменное имя")
    return c
