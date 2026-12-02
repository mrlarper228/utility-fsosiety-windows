#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fsosiety mod by mr.larper
"""
import os, sys, time, random, json, string, base64, hashlib, urllib.parse, colorsys, re, math, webbrowser
import socket, threading, subprocess, ssl, urllib.request, urllib.error, shutil
from queue import Queue
from concurrent.futures import ThreadPoolExecutor, as_completed
import pygame

WIDTH, HEIGHT = 1040, 680
FONT_SIZE = 20
FPS = 30
BG_COLOR = (4, 2, 10)
RED_BRIGHT = (255, 70, 90)
RED_MAIN = (255, 0, 51)
RED_DIM = (90, 0, 20)
WHITE = (255, 255, 255)

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

API_FILE = os.path.join(BASE_DIR, "api_keys.json")
if not os.path.exists(API_FILE):
    API_FILE = os.path.join(BASE_DIR, "..", "api_keys.json")

API = {
    "virustotal": os.getenv("VT_API_KEY", ""),
    "abstract_email": os.getenv("ABSTRACT_API_KEY", ""),
    "abuseipdb": os.getenv("ABUSEIPDB_API_KEY", ""),
    "urlscan": os.getenv("URLSCAN_API_KEY", ""),
    "numverify": os.getenv("NUMVERIFY_API_KEY", ""),
}
if os.path.exists(API_FILE):
    try:
        with open(API_FILE, "r", encoding="utf-8") as _f:
            _loaded = json.load(_f)
            if isinstance(_loaded, dict):
                if "abstract" in _loaded and not _loaded.get("abstract_email"):
                    _loaded["abstract_email"] = _loaded["abstract"]
                API.update(_loaded)
    except Exception:
        pass


def get_api_key(name):
    if name == "abstract_email":
        return API.get("abstract_email") or API.get("abstract") or ""
    return API.get(name, "")


WIFI_WORDLIST = os.path.join(BASE_DIR, "BIG-WPA-LIST-2")

THEMES = {
    "rainbow": ((255, 70, 90), (255, 0, 51), (90, 0, 20)),
    "red": ((255, 70, 90), (255, 0, 51), (90, 0, 20)),
    "blue": ((90, 190, 255), (0, 115, 255), (0, 35, 90)),
    "green": ((100, 255, 150), (0, 190, 85), (0, 65, 30)),
    "yellow": ((255, 235, 100), (245, 190, 0), (100, 75, 0)),
}

LANGUAGES = ["English", "Русский", "Українська"]
UI_TEXT = {
    "English": {
        "settings": "SETTINGS",
        "theme": "Theme",
        "language": "Language",
        "credits": "Credits",
        "back": "ESC: back",
        "hint": "UP/DOWN: select   LEFT/RIGHT: change   ENTER: open",
        "hud_hint": "[UP/DOWN] move   [TAB] switch panel   [ENTER] select   [F] settings   [ESC] quit",
        "network": "NETWORK",
        "osint": "OSINT",
        "utilities": "[ U ] UTILITIES  (encode/decode, hashes, password strength, ...)",
        "running": "Running",
        "input_hint": "Type input, ENTER to run, ESC back",
        "multi_hint": "Multi-field input — fill all, then ENTER on last",
        "multi_foot": "[TAB] next field   [ENTER] run   [ESC] back",
        "results": "Results",
        "credits_line1": "fsosiety mod by mr.larper",
        "credits_line2": "уёбищный программист | Mr. Larper",
        "credits_line3": "TikTok: https://www.tiktok.com/@eliottaldersonn",
    },
    "Русский": {
        "settings": "НАСТРОЙКИ",
        "theme": "Тема",
        "language": "Язык",
        "credits": "Авторы",
        "back": "ESC: назад",
        "hint": "ВВЕРХ/ВНИЗ: выбор   ВЛЕВО/ВПРАВО: изменить   ENTER: открыть",
        "hud_hint": "[ВВЕРХ/ВНИЗ] выбор   [TAB] панель   [ENTER] запуск   [F] настройки   [ESC] выход",
        "network": "СЕТЬ",
        "osint": "OSINT / ШЕРЛОК",
        "utilities": "[ U ] УТИЛИТЫ  (кодирование, хэши, проверка пароля, ...)",
        "running": "Выполняется",
        "input_hint": "Введите данные, ENTER — запуск, ESC — назад",
        "multi_hint": "Несколько полей — заполните все, затем ENTER на последнем",
        "multi_foot": "[TAB] след. поле   [ENTER] запуск   [ESC] назад",
        "results": "Результаты",
        "credits_line1": "fsosiety mod by mr.larper",
        "credits_line2": "уёбищный программист | Mr. Larper",
        "credits_line3": "TikTok: https://www.tiktok.com/@eliottaldersonn",
    },
    "Українська": {
        "settings": "НАЛАШТУВАННЯ",
        "theme": "Тема",
        "language": "Мова",
        "credits": "Автори",
        "back": "ESC: назад",
        "hint": "ВГОРУ/ВНИЗ: вибір   ВЛІВО/ВПРАВО: змінити   ENTER: відкрити",
        "hud_hint": "[ВГОРУ/ВНИЗ] вибір   [TAB] панель   [ENTER] запуск   [F] налаштування   [ESC] вихід",
        "network": "МЕРЕЖА",
        "osint": "OSINT / ШЕРЛОК",
        "utilities": "[ U ] УТИЛІТИ  (кодування, хеші, перевірка пароля, ...)",
        "running": "Виконується",
        "input_hint": "Введіть дані, ENTER — запуск, ESC — назад",
        "multi_hint": "Кілька полів — заповніть усі, потім ENTER на останньому",
        "multi_foot": "[TAB] наст. поле   [ENTER] запуск   [ESC] назад",
        "results": "Результати",
        "credits_line1": "fsosiety mod by mr.larper",
        "credits_line2": "уёбищный программист | Mr. Larper",
        "credits_line3": "TikTok: https://www.tiktok.com/@eliottaldersonn",
    },
}

TOOLS_I18N = {
    "Network Scan": {"English": ("Network Scan", "scan subnet hosts"), "Русский": ("Скан сети", "поиск активных хостов в подсети"), "Українська": ("Скан мережі", "пошук активних хостів у підмережі")},
    "Device Discovery": {"English": ("Device Discovery", "ARP / mDNS / SSDP sweep"), "Русский": ("Поиск устройств", "сканирование ARP / mDNS / SSDP"), "Українська": ("Пошук пристроїв", "сканування ARP / mDNS / SSDP")},
    "Traffic Analysis": {"English": ("Traffic Analysis", "sniff & parse packets"), "Русский": ("Анализ трафика", "перехват и разбор пакетов"), "Українська": ("Аналіз трафіку", "перехоплення та розбір пакетів")},
    "Stress Testing": {"English": ("Stress Testing", "controlled load / rate probe"), "Русский": ("Стресс-тест", "проверка нагрузки на URL/хост"), "Українська": ("Стрес-тест", "перевірка навантаження на URL/хост")},
    "Netcat / Socat": {"English": ("Netcat / Socat", "raw TCP/UDP relay & listener"), "Русский": ("Netcat / Socat", "прямое TCP-подключение и баннер"), "Українська": ("Netcat / Socat", "пряме TCP-підключення та банер")},
    "Brute WiFi": {"English": ("Brute WiFi", "WPA handshake dictionary check"), "Русский": ("Brute WiFi", "перебор WPA handshake по словарю"), "Українська": ("Brute WiFi", "перебір WPA handshake за словником")},
    "Vuln Scanners": {"English": ("Vuln Scanners", "service & port probing"), "Русский": ("Сканер портов", "многопоточная проверка портов и баннеров"), "Українська": ("Сканер портів", "багатопотокова перевірка портів і банерів")},
    "Local Network Info": {"English": ("Local Network Info", "local IP and hostname details"), "Русский": ("Локальная сеть", "локальные IP и имя хоста"), "Українська": ("Локальна мережа", "локальні IP та ім'я хоста")},
    "TCP Latency Probe": {"English": ("TCP Latency Probe", "single-connection response timing"), "Русский": ("TCP пинг / задержка", "время TCP-рукопожатия"), "Українська": ("TCP пінг / затримка", "час TCP-рукостискання")},
    "Traceroute": {"English": ("Traceroute", "trace the route to a host"), "Русский": ("Трассировка", "маршрут пакетов до хоста"), "Українська": ("Трасування", "маршрут пакетів до хоста")},
    "Gateway Discovery": {"English": ("Gateway Discovery", "show the system default gateway"), "Русский": ("Шлюз по умолчанию", "показать системный шлюз"), "Українська": ("Шлюз за замовчуванням", "показати системний шлюз")},
    "DDoS Attack": {"English": ("DoS generator", "TCP connection load generator"), "Русский": ("DoS генератор", "генератор TCP-подключений"), "Українська": ("DoS генератор", "генератор TCP-підключень")},
    "Public IP Lookup": {"English": ("Public IP Lookup", "public egress IP and ASN metadata"), "Русский": ("Внешний IP", "публичный IP, страна и провайдер"), "Українська": ("Зовнішній IP", "публічний IP, країна та провайдер")},
    "DNS Record Lookup": {"English": ("DNS Record Lookup", "resolve A, AAAA, MX, NS and TXT records"), "Русский": ("DNS записи", "проверка A, AAAA, MX, NS, TXT"), "Українська": ("DNS записи", "перевірка A, AAAA, MX, NS, TXT")},
    "HTTP Reachability": {"English": ("HTTP Reachability", "check HTTP status, redirects and response time"), "Русский": ("Доступность HTTP", "статус ответа, редиректы и скорость"), "Українська": ("Доступність HTTP", "статус відповіді, редиректи та швидкість")},
    "TCP Port Check": {"English": ("TCP Port Check", "check one TCP port on a host"), "Русский": ("Проверка TCP порта", "проверка одного порта на хосте"), "Українська": ("Перевірка TCP порту", "перевірка одного порту на хості")},
    "Sherlock Username Search": {"English": ("Sherlock (OSINT)", "search username across 40+ social networks"), "Русский": ("Шерлок (Sherlock)", "поиск ника по 40+ соцсетям и сайтам"), "Українська": ("Шерлок (Sherlock)", "пошук ніку по 40+ соцмережах і сайтах")},
    "Domain / DNS / Web Infra": {"English": ("Domain / DNS / Web Infra", "WHOIS, DNS, subdomains, tech"), "Русский": ("Домен и инфраструктура", "DNS, RDAP и заголовки сайта"), "Українська": ("Домен та інфраструктура", "DNS, RDAP та заголовки сайту")},
    "People / Username / Social": {"English": ("People / Username / Social", "handle & profile correlation"), "Русский": ("Поиск по нику (базовый)", "проверка профилей в соцсетях"), "Українська": ("Пошук за ніком (базовий)", "перевірка профілів у соцмережах")},
    "Discord Lookup by ID": {"English": ("Discord Lookup by ID", "Discord snowflake / account creation info"), "Русский": ("Discord по ID", "дата создания аккаунта по Snowflake ID"), "Українська": ("Discord за ID", "дата створення акаунта за Snowflake ID")},
    "Creds & Breaches": {"English": ("Creds & Breaches", "leaked credential lookup"), "Русский": ("Проверка утечек", "проверка email по базам утечек и Gravatar"), "Українська": ("Перевірка витоків", "перевірка email за базами витоків і Gravatar")},
    "VirusTotal": {"English": ("VirusTotal", "file / URL / hash reputation"), "Русский": ("VirusTotal", "проверка URL / IP / домена по API"), "Українська": ("VirusTotal", "перевірка URL / IP / домену за API")},
    "Abstract Email": {"English": ("Abstract Email", "email validation & risk"), "Русский": ("Проверка Email", "валидация почты через Abstract API"), "Українська": ("Перевірка Email", "валідація пошти через Abstract API")},
    "AbuseIPDB": {"English": ("AbuseIPDB", "IP reputation & reports"), "Русский": ("AbuseIPDB", "репутация IP и жалобы"), "Українська": ("AbuseIPDB", "репутація IP та скарги")},
    "URLScan": {"English": ("URLScan", "webpage scan & screenshot"), "Русский": ("URLScan", "сканирование веб-страницы"), "Українська": ("URLScan", "сканування веб-сторінки")},
    "NumVerify": {"English": ("NumVerify", "phone number validation"), "Русский": ("Проверка номера", "информация о номере телефона"), "Українська": ("Перевірка номера", "інформація про номер телефону")},
    "HTTP Security Headers": {"English": ("HTTP Security Headers", "audit common browser security headers"), "Русский": ("HTTP заголовки защиты", "аудит HSTS, CSP, X-Frame-Options"), "Українська": ("HTTP заголовки захисту", "аудит HSTS, CSP, X-Frame-Options")},
    "RDAP Domain Lookup": {"English": ("RDAP Domain Lookup", "domain registration metadata"), "Русский": ("RDAP домена", "дата регистрации и NS-серверы"), "Українська": ("RDAP домену", "дата реєстрації та NS-сервери")},
    "SPF / DMARC Audit": {"English": ("SPF / DMARC Audit", "email-domain anti-spoofing records"), "Русский": ("Аудит SPF / DMARC", "проверка почтовой защиты домена"), "Українська": ("Аудит SPF / DMARC", "перевірка поштового захисту домену")},
    "DNSSEC Check": {"English": ("DNSSEC Check", "inspect DNSSEC DNSKEY and DS records"), "Русский": ("Проверка DNSSEC", "записи DNSKEY и DS домена"), "Українська": ("Перевірка DNSSEC", "записи DNSKEY та DS домену")},
    "TLS Certificate Inspector": {"English": ("TLS Certificate Inspector", "inspect a host TLS certificate"), "Русский": ("SSL/TLS сертификат", "проверка сертификата и срока действия"), "Українська": ("SSL/TLS сертифікат", "перевірка сертифіката та терміну дії")},
    "Certificate Transparency": {"English": ("Certificate Transparency", "search public TLS certificate records"), "Русский": ("Поиск поддоменов (crt.sh)", "поиск сертификатов в логах CT"), "Українська": ("Пошук піддоменів (crt.sh)", "пошук сертифікатів у логах CT")},
}

CHARSET = (
    "日ﾊﾐﾋｰｳｼﾅﾓﾆｻﾜﾂｵﾘｱﾎﾃﾏｹﾒｴｶｷﾑﾕﾗｾﾈｽﾀﾇﾍ"
    + string.ascii_uppercase + string.digits + "#$%&*<>/\\"
)


def hsv_color(h, s=0.95, v=1.0):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, s, v)
    return int(r * 255), int(g * 255), int(b * 255)


def render_rainbow_text(font, text, hue_offset=0.0, step=0.045, sat=0.9, val=1.0):
    glyphs = []
    total_w = 0
    max_h = 0
    for idx, ch in enumerate(text):
        col = hsv_color(hue_offset + idx * step, sat, val)
        surf = font.render(ch, True, col)
        glyphs.append(surf)
        total_w += surf.get_width()
        max_h = max(max_h, surf.get_height())
    out = pygame.Surface((max(1, total_w), max(1, max_h)), pygame.SRCALPHA)
    x = 0
    for surf in glyphs:
        out.blit(surf, (x, 0))
        x += surf.get_width()
    return out


def pick_credit_font(size):
    preferred = ["georgia", "timesnewroman", "garamond", "palatinolinotype", "bookantiqua"]
    available = pygame.font.get_fonts()
    for name in preferred:
        if name in available:
            return pygame.font.SysFont(name, size, italic=True, bold=True)
    return pygame.font.SysFont(None, size, italic=True, bold=True)


def boot_intro(screen, clock):
    RAIN_DURATION_MS = 2800
    CREDIT_HOLD_MS = 2200
    EXIT_DURATION_MS = 800
    TITLE_TEXT = "fsosiety mod by mr.larper"
    SUBTITLE = "уёбищный программист"

    rain_font = pygame.font.SysFont("couriernew", FONT_SIZE, bold=True)
    credit_font = pick_credit_font(46)
    sub_font = pygame.font.SysFont("couriernew", 22, bold=True)
    prompt_font = pygame.font.SysFont("couriernew", 20, bold=True)

    cols = WIDTH // FONT_SIZE
    drops = [random.randint(-30, 0) for _ in range(cols)]
    col_hue = [random.random() for _ in range(cols)]
    col_speed = [random.uniform(0.7, 1.4) for _ in range(cols)]

    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.set_alpha(34)
    fade_surface.fill(BG_COLOR)

    start_ticks = pygame.time.get_ticks()
    show_credit = False
    credit_alpha = 0
    pulse_t = 0.0
    hue_shift = 0.0
    credit_start = None
    prompt_ready = False
    proceed = False
    exiting = False
    exit_start = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    pygame.quit(); sys.exit()
                elif event.key == pygame.K_SPACE:
                    show_credit = True
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and not exiting:
                    show_credit = True
                    exiting = True
                    exit_start = pygame.time.get_ticks()

        elapsed = pygame.time.get_ticks() - start_ticks
        if elapsed > RAIN_DURATION_MS:
            show_credit = True
        if show_credit and credit_start is None:
            credit_start = pygame.time.get_ticks()

        hue_shift = (hue_shift + 0.0045) % 1.0
        screen.blit(fade_surface, (0, 0))

        step_chance = 0.04 if show_credit else 0.09
        speed_mult = 1.0
        if exiting:
            speed_mult = 1.0 + 3.0 * min(1.0, (pygame.time.get_ticks() - exit_start) / EXIT_DURATION_MS)

        for i in range(cols):
            x = i * FONT_SIZE
            y = drops[i] * FONT_SIZE
            lead_hue = (col_hue[i] + hue_shift) % 1.0
            screen.blit(rain_font.render(random.choice(CHARSET), True, hsv_color(lead_hue, 0.35, 1.0)), (x, y))
            trail_hue = (col_hue[i] + hue_shift + 0.03) % 1.0
            screen.blit(rain_font.render(random.choice(CHARSET), True, hsv_color(trail_hue, 0.95, 0.92)), (x, y - FONT_SIZE))
            screen.blit(rain_font.render(random.choice(CHARSET), True, hsv_color(trail_hue, 0.9, 0.38)), (x, y - 2 * FONT_SIZE))

            if y > HEIGHT and random.random() > (1 - step_chance):
                drops[i] = 0
                col_hue[i] = random.random()
            else:
                drops[i] += col_speed[i] * speed_mult

        if show_credit:
            pulse_t += 0.09
            credit_alpha = min(255, credit_alpha + 12)
            pulse = 0.5 + 0.5 * math.sin(pulse_t)
            scale_pulse = 1.0 + 0.02 * pulse

            title_surf = render_rainbow_text(credit_font, TITLE_TEXT, hue_shift * 2.0, step=0.09, sat=0.92, val=1.0)
            w, h = title_surf.get_size()
            title_surf = pygame.transform.smoothscale(
                title_surf, (max(1, int(w * scale_pulse)), max(1, int(h * scale_pulse)))
            )
            text_rect = title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 18))

            glow_layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            for k in range(5):
                offset = 4 + k * 3
                glow_col = hsv_color(hue_shift * 2.0 + k * 0.08, 0.95, 0.9)
                glow_text = credit_font.render(TITLE_TEXT, True, glow_col)
                glow_text.set_alpha(max(0, 75 - k * 12))
                for dx, dy in [(-offset, 0), (offset, 0), (0, -offset), (0, offset)]:
                    glow_layer.blit(glow_text, text_rect.move(dx, dy), special_flags=pygame.BLEND_RGBA_ADD)
            glow_layer.set_alpha(credit_alpha)
            screen.blit(glow_layer, (0, 0))

            title_surf.set_alpha(credit_alpha)
            screen.blit(title_surf, text_rect)

            sub_surf = render_rainbow_text(sub_font, SUBTITLE, hue_shift * 2.5 + 0.3, step=0.04, sat=0.85, val=1.0)
            sub_surf.set_alpha(credit_alpha)
            screen.blit(sub_surf, sub_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 54)))

            if credit_start and (pygame.time.get_ticks() - credit_start) >= CREDIT_HOLD_MS:
                prompt_ready = True
            if prompt_ready and (pygame.time.get_ticks() // 450) % 2 == 0:
                p_surf = render_rainbow_text(prompt_font, "Press ENTER to continue", hue_shift * 3.0, step=0.03)
                screen.blit(p_surf, p_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 108)))

        for y in range(0, HEIGHT, 4):
            pygame.draw.line(screen, (0, 0, 0, 18), (0, y), (WIDTH, y))

        if exiting:
            exit_t = min(1.0, (pygame.time.get_ticks() - exit_start) / EXIT_DURATION_MS)
            ring_radius = int(exit_t * max(WIDTH, HEIGHT) * 0.9)
            ring_alpha = int(200 * (1.0 - exit_t))
            if ring_alpha > 0:
                ring_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                pygame.draw.circle(ring_surf, (*hsv_color(hue_shift * 2), ring_alpha),
                                   (WIDTH // 2, HEIGHT // 2), ring_radius, width=10)
                screen.blit(ring_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
            black_alpha = int(255 * (exit_t ** 1.5))
            if black_alpha > 0:
                black = pygame.Surface((WIDTH, HEIGHT))
                black.set_alpha(black_alpha)
                black.fill((0, 0, 0))
                screen.blit(black, (0, 0))
            if exit_t >= 1.0:
                proceed = True

        pygame.display.flip()
        clock.tick(60)
        if proceed:
            break


NETWORK_TOOLS = [
    ("Network Scan",            "scan subnet hosts"),
    ("Device Discovery",        "ARP / mDNS / SSDP sweep"),
    ("Traffic Analysis",        "sniff & parse packets"),
    ("Stress Testing",          "controlled load / rate probe"),
    ("Netcat / Socat",          "raw TCP/UDP relay & listener"),
    ("Brute WiFi",              "WPA handshake dictionary check"),
    ("Vuln Scanners",           "service & CVE probing"),
    ("Local Network Info",      "local IP and hostname details"),
    ("TCP Latency Probe",       "single-connection response timing"),
    ("Traceroute",              "trace the route to a host"),
    ("Gateway Discovery",       "show the system default gateway"),
    ("DDoS Attack",             "TCP connection load generator"),
    ("Public IP Lookup",        "public egress IP and ASN metadata"),
    ("DNS Record Lookup",       "resolve A, AAAA, MX, NS and TXT records"),
    ("HTTP Reachability",       "check HTTP status, redirects and response time"),
    ("TCP Port Check",          "check one TCP port on a host"),
]

OSINT_TOOLS = [
    ("Sherlock Username Search", "search username across 40+ social networks"),
    ("Domain / DNS / Web Infra", "WHOIS, DNS, subdomains, tech"),
    ("People / Username / Social", "handle & profile correlation"),
    ("Discord Lookup by ID",       "Discord snowflake / account creation info"),
    ("Creds & Breaches",          "leaked credential lookup"),
    ("VirusTotal",               "file / URL / hash reputation"),
    ("Abstract Email",           "email validation & risk"),
    ("AbuseIPDB",                "IP reputation & reports"),
    ("URLScan",                  "webpage scan & screenshot"),
    ("NumVerify",                "phone number validation"),
    ("HTTP Security Headers",    "audit common browser security headers"),
    ("RDAP Domain Lookup",       "domain registration metadata"),
    ("SPF / DMARC Audit",        "email-domain anti-spoofing records"),
    ("DNSSEC Check",             "inspect DNSSEC DNSKEY and DS records"),
    ("TLS Certificate Inspector", "inspect a host TLS certificate"),
    ("Certificate Transparency", "search public TLS certificate records"),
]

UTILITIES = [
    ("Base64 Encode", "text -> base64"), ("Base64 Decode", "base64 -> text"),
    ("Base32 Encode", "text -> base32"), ("Base32 Decode", "base32 -> text"),
    ("Hex Encode", "text -> hex"), ("Hex Decode", "hex -> text"),
    ("URL Encode", "text -> url-encoded"), ("URL Decode", "url-encoded -> text"),
    ("MD5 Hash", "text -> md5"), ("SHA256 Hash", "text -> sha256"),
    ("ROT13", "rotate 13"), ("Reverse String", "reverse text"),
    ("Password Strength", "score a password"), ("Char / Word Count", "count chars/words/lines"),
]


state = {
    "mode": "hud", "tool": None, "util_sel": 0, "tool_start": 0,
    "tool_done": False, "tool_results": [], "tool_status": "",
    "util_input": "", "util_output": "", "util_ran": False,
    "panel": 0, "sel": 0, "scroll": 0, "running_thread": None,
    "input_prompt": None, "input_value": "", "input_active": False,
    "input_fields": [], "input_field_idx": 0, "multi_input": False,
    "_pending": None, "theme": "rainbow", "language": "Русский", "settings_sel": 0, "panel_scroll": [0, 0],
}


def apply_theme():
    global RED_BRIGHT, RED_MAIN, RED_DIM
    RED_BRIGHT, RED_MAIN, RED_DIM = THEMES.get(state["theme"], THEMES["rainbow"])


def update_theme_colors():
    global RED_BRIGHT, RED_MAIN, RED_DIM
    if state["theme"] != "rainbow":
        return
    hue = (time.time() * 0.28) % 1.0
    RED_BRIGHT = hsv_color(hue, 0.78, 1.0)
    RED_MAIN = hsv_color(hue + 0.06, 0.96, 0.88)
    RED_DIM = hsv_color(hue + 0.12, 0.88, 0.42)


def ui_label(key):
    return UI_TEXT.get(state["language"], UI_TEXT["English"]).get(key, key)


def tool_display(name, default_desc):
    lang = state["language"]
    return TOOLS_I18N.get(name, {}).get(lang, (name, default_desc))


def draw_settings_button(screen, font):
    rect = pygame.Rect(16, 12, 165, 30)
    pygame.draw.rect(screen, RED_MAIN, rect, 2)
    label = font.render(f"[F] {ui_label('settings')}", True, RED_BRIGHT)
    screen.blit(label, (rect.x + 8, rect.y + 6))
    return rect


def draw_settings(screen, fonts):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    screen.blit(big.render(ui_label("settings"), True, RED_BRIGHT), (24, 58))
    options = [ui_label("theme"), ui_label("language"), ui_label("credits")]
    values = [state["theme"].upper(), state["language"], ""]
    y = 130
    for i, label in enumerate(options):
        active = i == state["settings_sel"]
        color = RED_BRIGHT if active else RED_MAIN
        suffix = f" : {values[i]}" if values[i] else ""
        screen.blit(f.render(("> " if active else "  ") + label + suffix, True, color), (40, y))
        y += 48
    screen.blit(small.render(ui_label("hint"), True, RED_DIM), (24, HEIGHT - 48))
    screen.blit(small.render(ui_label("back"), True, RED_DIM), (24, HEIGHT - 24))


def draw_credits(screen, fonts):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    title = big.render(ui_label("credits"), True, RED_BRIGHT)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 170)))
    a = f.render(ui_label("credits_line1"), True, RED_BRIGHT)
    author_text = "уёбищный программист"
    b = render_rainbow_text(f, author_text, (time.time() * 0.22) % 1.0, step=0.045, sat=0.95, val=1.0)
    c = small.render(ui_label("credits_line3"), True, RED_BRIGHT)
    screen.blit(a, a.get_rect(center=(WIDTH // 2, 255)))
    author_rect = b.get_rect(center=(WIDTH // 2, 305))
    screen.blit(b, author_rect)
    pygame.draw.line(screen, RED_BRIGHT, (author_rect.left, author_rect.bottom + 3),
                     (author_rect.right, author_rect.bottom + 3), 2)
    screen.blit(c, c.get_rect(center=(WIDTH // 2, 355)))
    screen.blit(small.render(ui_label("back"), True, RED_DIM), (24, HEIGHT - 24))


def draw_hud(screen, fonts):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    draw_settings_button(screen, f)

    if state["theme"] == "rainbow":
        hue = (time.time() * 0.35) % 1.0
        header_surf = render_rainbow_text(big, "fsosiety mod by mr.larper", hue, step=0.03)
    else:
        header_surf = big.render("fsosiety mod by mr.larper", True, RED_BRIGHT)
    screen.blit(header_surf, header_surf.get_rect(center=(WIDTH // 2 + 60, 26)))

    y = 54
    panel_w = (WIDTH - 60) // 2
    panels = [(ui_label("network"), NETWORK_TOOLS), (ui_label("osint"), OSINT_TOOLS)]
    for pi, (pname, tools) in enumerate(panels):
        px = 20 + pi * (panel_w + 20)
        rect = pygame.Rect(px, y, panel_w, HEIGHT - y - 72)
        border_col = hsv_color((time.time() * 0.3 + pi * 0.35) % 1.0, 0.9, 0.95) if state["theme"] == "rainbow" else RED_MAIN
        pygame.draw.rect(screen, border_col, rect, 2)
        screen.blit(f.render(f"[ {pname} ]", True, RED_BRIGHT), (px + 10, y + 6))
        list_top = y + 32
        list_bottom = rect.bottom - 8
        row_height = 38
        visible_rows = max(1, (list_bottom - list_top) // row_height)
        max_scroll = max(0, len(tools) - visible_rows)

        if pi == state["panel"]:
            if state["sel"] < state["panel_scroll"][pi]:
                state["panel_scroll"][pi] = state["sel"]
            elif state["sel"] >= state["panel_scroll"][pi] + visible_rows:
                state["panel_scroll"][pi] = state["sel"] - visible_rows + 1
        state["panel_scroll"][pi] = max(0, min(max_scroll, state["panel_scroll"][pi]))

        old_clip = screen.get_clip()
        screen.set_clip(pygame.Rect(px + 3, list_top, panel_w - 8, list_bottom - list_top))
        first = state["panel_scroll"][pi]
        last = min(len(tools), first + visible_rows)
        for i in range(first, last):
            raw_name, raw_desc = tools[i]
            disp_name, disp_desc = tool_display(raw_name, raw_desc)
            ry = list_top + (i - first) * row_height
            active = (pi == state["panel"] and i == state["sel"])
            if state["theme"] == "rainbow":
                row_hue = (time.time() * 0.25 + i * 0.045 + pi * 0.2) % 1.0
                color = hsv_color(row_hue, 0.55 if active else 0.9, 1.0 if active else 0.85)
            else:
                color = RED_BRIGHT if active else RED_MAIN
            screen.blit(f.render(f"{'>' if active else ' '} {disp_name}", True, color), (px + 6, ry))
            screen.blit(small.render(f"    {disp_desc}", True, RED_MAIN if active else RED_DIM), (px + 6, ry + 17))
        screen.set_clip(old_clip)

        if len(tools) > visible_rows:
            track = pygame.Rect(rect.right - 8, list_top, 3, list_bottom - list_top)
            pygame.draw.rect(screen, RED_DIM, track)
            thumb_h = max(18, int(track.height * visible_rows / len(tools)))
            thumb_y = track.y + int((track.height - thumb_h) * state["panel_scroll"][pi] / max(1, max_scroll))
            pygame.draw.rect(screen, RED_BRIGHT if pi == state["panel"] else RED_MAIN,
                             pygame.Rect(track.x, thumb_y, track.width, thumb_h))

    uy = HEIGHT - 62
    uc = RED_BRIGHT if state["panel"] == 2 else RED_MAIN
    screen.blit(f.render(f"{'>' if state['panel'] == 2 else ' '} {ui_label('utilities')}", True, uc), (20, uy))
    foot = small.render(ui_label("hud_hint"), True, RED_DIM)
    screen.blit(foot, foot.get_rect(center=(WIDTH // 2, HEIGHT - 16)))


def draw_tool(screen, fonts, tool_name):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    disp_name, _ = tool_display(tool_name, "")
    screen.blit(big.render(disp_name, True, RED_BRIGHT), (20, 20))

    if state["multi_input"]:
        y = 56
        screen.blit(f.render(ui_label("multi_hint"), True, RED_MAIN), (20, y)); y += 24
        for i, (label, val) in enumerate(state["input_fields"]):
            active = i == state["input_field_idx"]
            col = RED_BRIGHT if active else RED_MAIN
            screen.blit(small.render(label, True, col), (20, y)); y += 16
            boxr = pygame.Rect(20, y, WIDTH - 40, 24)
            pygame.draw.rect(screen, RED_MAIN, boxr, 2)
            disp = val + ("|" if active and (pygame.time.get_ticks() // 500) % 2 == 0 else "")
            screen.blit(small.render(disp, True, RED_BRIGHT if active else RED_DIM), (26, y + 4)); y += 32
        screen.blit(small.render(ui_label("multi_foot"), True, RED_DIM), (20, HEIGHT - 24))
        return

    if state["input_active"]:
        screen.blit(f.render(state["input_prompt"] or "Input:", True, RED_MAIN), (20, 60))
        boxr = pygame.Rect(20, 82, WIDTH - 40, 28)
        pygame.draw.rect(screen, RED_MAIN, boxr, 2)
        inp_surf = f.render(state["input_value"] + ("|" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "), True, RED_BRIGHT)
        screen.blit(inp_surf, (26, 86))
        screen.blit(small.render(ui_label("input_hint"), True, RED_DIM), (20, 118))
        return

    if not state["tool_done"]:
        dots = "." * ((pygame.time.get_ticks() // 400) % 4)
        screen.blit(f.render(f"{ui_label('running')} {disp_name}{dots}", True, RED_MAIN), (20, 60))
        if state["tool_status"]:
            screen.blit(small.render(state["tool_status"], True, RED_DIM), (20, 84))
        if tool_name == "DDoS Attack":
            for i, line in enumerate(state["tool_results"][-6:]):
                screen.blit(small.render(line, True, RED_BRIGHT), (20, 110 + i * 16))
        return

    y = 56
    screen.blit(f.render(f"{ui_label('results')} — {disp_name}", True, RED_MAIN), (20, y)); y += 22
    lines = state["tool_results"]
    visible = lines[state["scroll"]: state["scroll"] + 27]
    for line in visible:
        col = RED_BRIGHT if (line.startswith("[+]") or "FOUND" in line or "OPEN" in line or "НАЙДЕН" in line or "ОТКРЫТ" in line) else (RED_DIM if line.startswith("#") else RED_MAIN)
        screen.blit(small.render(line[:122], True, col), (20, y)); y += 15
    foot = f"[UP/DOWN] scroll   ({state['scroll']+1}/{max(1,len(lines)-26)})   [{ui_label('back')}]" if len(lines) > 27 else f"[{ui_label('back')}]"
    screen.blit(small.render(foot, True, RED_DIM), (20, HEIGHT - 18))


def draw_utils_menu(screen, fonts):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    screen.blit(big.render("UTILITIES", True, RED_BRIGHT), (20, 20))
    y = 56
    for i, (name, desc) in enumerate(UTILITIES):
        active = i == state["util_sel"]
        color = RED_BRIGHT if active else RED_MAIN
        screen.blit(f.render(f"{'>' if active else ' '} {name}", True, color), (20, y))
        screen.blit(small.render(f"    {desc}", True, RED_DIM if not active else RED_MAIN), (20, y + 16))
        y += 38
    screen.blit(small.render(f"[UP/DOWN] move   [ENTER] run   [{ui_label('back')}]", True, RED_DIM), (20, HEIGHT - 30))


def draw_util_run(screen, fonts):
    f, big, small = fonts
    screen.fill(BG_COLOR)
    name = UTILITIES[state["util_sel"]][0]
    screen.blit(big.render(name, True, RED_BRIGHT), (20, 20))
    screen.blit(f.render("Input:", True, RED_MAIN), (20, 60))
    boxr = pygame.Rect(20, 82, WIDTH - 40, 28)
    pygame.draw.rect(screen, RED_MAIN, boxr, 2)
    inp_surf = f.render(state["util_input"] + ("|" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "), True, RED_BRIGHT)
    screen.blit(inp_surf, (26, 86))
    screen.blit(small.render(ui_label("input_hint"), True, RED_DIM), (20, 118))
    if state["util_ran"]:
        screen.blit(f.render("Output:", True, RED_MAIN), (20, 150))
        out = state["util_output"]
        y = 174
        for chunk in [out[i:i+98] for i in range(0, len(out), 98)] or [""]:
            screen.blit(small.render(chunk, True, RED_BRIGHT), (20, y)); y += 16


# ---------- Sherlock OSINT ----------
def tool_sherlock(target, results):
    user = target.strip().lstrip("@")
    if not user or len(user) > 64 or not re.fullmatch(r"[A-Za-z0-9_.-]+", user):
        results.append("# Введите корректный ник (латиница, цифры, точка, подчёркивание, дефис)")
        return

    if shutil.which("sherlock"):
        results.append(f"[+] Найден Sherlock CLI — поиск '{user}'...")
        try:
            proc = subprocess.run(
                ["sherlock", user, "--print-found", "--timeout", "6"],
                capture_output=True, text=True, timeout=60
            )
            for line in proc.stdout.splitlines():
                if line.strip():
                    results.append(line.strip()[:120])
            return
        except Exception as exc:
            results.append(f"# Ошибка CLI, резервный режим ({exc})")

    sites = {
        "GitHub": f"https://github.com/{user}",
        "GitLab": f"https://gitlab.com/{user}",
        "Codeberg": f"https://codeberg.org/{user}",
        "Reddit": f"https://www.reddit.com/user/{user}/",
        "Twitter / X": f"https://x.com/{user}",
        "Instagram": f"https://www.instagram.com/{user}/",
        "TikTok": f"https://www.tiktok.com/@{user}",
        "YouTube": f"https://www.youtube.com/@{user}",
        "Twitch": f"https://www.twitch.tv/{user}",
        "Telegram": f"https://t.me/{user}",
        "Steam": f"https://steamcommunity.com/id/{user}/",
        "Pinterest": f"https://www.pinterest.com/{user}/",
        "Medium": f"https://medium.com/@{user}",
        "Dev.to": f"https://dev.to/{user}",
        "Habr": f"https://habr.com/ru/users/{user}/",
        "Pikabu": f"https://pikabu.ru/@{user}",
        "VK": f"https://vk.com/{user}",
        "SoundCloud": f"https://soundcloud.com/{user}",
        "Spotify": f"https://open.spotify.com/user/{user}",
        "Last.fm": f"https://www.last.fm/user/{user}",
        "Behance": f"https://www.behance.net/{user}",
        "Dribbble": f"https://dribbble.com/{user}",
        "DeviantArt": f"https://www.deviantart.com/{user}",
        "Flickr": f"https://www.flickr.com/people/{user}/",
        "Vimeo": f"https://vimeo.com/{user}",
        "Patreon": f"https://www.patreon.com/{user}",
        "BuyMeACoffee": f"https://www.buymeacoffee.com/{user}",
        "Linktree": f"https://linktr.ee/{user}",
        "About.me": f"https://about.me/{user}",
        "Keybase": f"https://keybase.io/{user}",
        "HackerNews": f"https://news.ycombinator.com/user?id={user}",
        "ProductHunt": f"https://www.producthunt.com/@{user}",
        "npm": f"https://www.npmjs.com/~{user}",
        "PyPI": f"https://pypi.org/user/{user}/",
        "DockerHub": f"https://hub.docker.com/u/{user}",
        "Replit": f"https://replit.com/@{user}",
        "CodePen": f"https://codepen.io/{user}",
        "Kaggle": f"https://www.kaggle.com/{user}",
        "LeetCode": f"https://leetcode.com/{user}/",
        "Roblox": f"https://www.roblox.com/user.aspx?username={user}",
        "Chess.com": f"https://www.chess.com/member/{user}",
        "Lichess": f"https://lichess.org/@/{user}",
        "Pastebin": f"https://pastebin.com/u/{user}",
        "Archive.org": f"https://archive.org/details/@{user}",
    }

    results.append(f"[+] Поиск Sherlock OSINT для: {user} ({len(sites)} площадок)")
    found_list = []

    def check_site(item):
        name, url = item
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36",
                "Accept-Language": "en-US,en;q=0.9",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                if resp.status < 400:
                    return (True, f"[+] FOUND  {name:<15} -> {url}")
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                return (False, f"    {name:<15} : доступ ограничен (HTTP {e.code})")
        except Exception:
            pass
        return (False, None)

    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = [pool.submit(check_site, item) for item in sites.items()]
        done_count = 0
        for fut in as_completed(futures):
            done_count += 1
            state["tool_status"] = f"Sherlock проверка: {done_count}/{len(sites)}"
            is_found, line = fut.result()
            if is_found and line:
                found_list.append(line)

    found_list.sort()
    results.extend(found_list)
    results.append(f"# Готово — найдено профилей: {len(found_list)} из {len(sites)}.")


# ---------- Network & OSINT Tools ----------
def tool_network_scan(target, results):
    results.append(f"[+] Сканирование подсети: {target}")
    import ipaddress
    try:
        net = ipaddress.ip_network(target, strict=False)
        hosts = list(net.hosts())[:256]
    except Exception:
        hosts = [target]
    results.append(f"# проверка {len(hosts)} хостов по портам 22/80/443/445/3389")
    open_hosts = []
    for h in hosts:
        for port in (22, 80, 443, 445, 3389):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.3)
                if s.connect_ex((str(h), port)) == 0:
                    if str(h) not in open_hosts:
                        open_hosts.append(str(h))
                        results.append(f"[+] {h}  UP  (порт {port})")
                s.close()
            except Exception:
                pass
    if not open_hosts:
        results.append("# активные хосты не найдены")
    results.append(f"# готово — активных хостов: {len(open_hosts)}")


def tool_device_discovery(results):
    results.append("[+] Поиск устройств (ARP / mDNS / SSDP)")
    try:
        out = subprocess.check_output(["arp", "-a"], stderr=subprocess.DEVNULL, text=True, timeout=5)
        for line in out.splitlines():
            if line.strip():
                results.append(line.strip()[:110])
    except Exception:
        results.append("# таблица ARP недоступна")

    results.append("# запрос mDNS...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        msg = b"\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x09_services\x07_dns-sd\x04_udp\x05local\x00\x00\x0c\x00\x01"
        sock.sendto(msg, ("224.0.0.251", 5353))
        try:
            _, addr = sock.recvfrom(4096)
            results.append(f"[+] ответ mDNS от {addr[0]}")
        except socket.timeout:
            results.append("# нет ответов mDNS (2с)")
        sock.close()
    except Exception as e:
        results.append(f"# ошибка mDNS: {e}")

    results.append("# запрос SSDP M-SEARCH...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(2)
        msg = ("M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1900\r\n"
               "MAN: \"ssdp:discover\"\r\nMX: 2\r\nST: ssdp:all\r\n\r\n")
        sock.sendto(msg.encode(), ("239.255.255.250", 1900))
        seen = set()
        while True:
            try:
                _, addr = sock.recvfrom(4096)
                if addr[0] not in seen:
                    seen.add(addr[0])
                    results.append(f"[+] устройство SSDP: {addr[0]}")
            except socket.timeout:
                break
        sock.close()
        if not seen:
            results.append("# нет ответов SSDP")
    except Exception as e:
        results.append(f"# ошибка SSDP: {e}")


def tool_traffic_analysis(results):
    results.append("[+] Анализ трафика")
    try:
        import scapy.all as scapy
        from collections import Counter
        state["tool_status"] = "Захват пакетов (до 60 шт. / 8 сек)..."
        pkts = scapy.sniff(count=60, timeout=8, store=True)
        results.append(f"# захвачено пакетов: {len(pkts)}")
        protos = Counter()
        for p in pkts:
            if p.haslayer(scapy.TCP):
                protos["TCP"] += 1
            elif p.haslayer(scapy.UDP):
                protos["UDP"] += 1
            elif p.haslayer(scapy.ICMP):
                protos["ICMP"] += 1
            else:
                protos["OTHER"] += 1
        for k, v in protos.items():
            results.append(f"  {k}: {v}")
        talkers = Counter()
        for p in pkts:
            if p.haslayer(scapy.IP):
                talkers[p[scapy.IP].src] += 1
        if talkers:
            results.append("# активные источники (top talkers):")
            for ip, c in talkers.most_common(10):
                results.append(f"  {ip}: {c}")
    except ImportError:
        results.append("# библиотека scapy не установлена — pip install scapy")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_stress_testing(target, results):
    results.append(f"[+] Стресс-тест: {target}")
    url = target if "://" in target else "http://" + target
    results.append(f"# целевой URL: {url}")
    count = 0
    errors = 0
    start = time.time()
    end = start + 8
    while time.time() < end:
        try:
            req = urllib.request.urlopen(url, timeout=3)
            req.read(64)
            count += 1
        except Exception:
            errors += 1
        if (count + errors) % 25 == 0:
            state["tool_status"] = f"ok={count} err={errors} ({time.time() - start:.1f}/8.0с)"
        if count + errors >= 500:
            break
    dur = time.time() - start
    results.append(f"# длительность: {dur:.1f}с")
    results.append(f"# успешных запросов: {count}")
    results.append(f"# ошибок: {errors}")
    results.append(f"# скорость: {(count / dur if dur else 0):.1f} req/s")


def tool_netcat_socat(host, results):
    results.append(f"[+] Подключение Netcat/Socat к {host}")
    h, p = (host.rsplit(":", 1) if ":" in host else (host, "80"))
    try:
        port = int(p)
        if not 1 <= port <= 65535:
            raise ValueError("порт вне диапазона 1-65535")
    except ValueError as e:
        results.append(f"# некорректный порт: {e}")
        return
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect((h, port))
        results.append("[+] соединение установлено")
        s.sendall(b"GET / HTTP/1.0\r\nHost: " + h.encode() + b"\r\n\r\n")
        data = b""
        while True:
            try:
                chunk = s.recv(4096)
                if not chunk:
                    break
                data += chunk
                if len(data) > 16384:
                    break
            except socket.timeout:
                break
        s.close()
        text = data.decode(errors="replace")
        for line in text.splitlines()[:40]:
            results.append("  " + line[:110])
        if not text:
            results.append("# данные не получены")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_brute_wifi(params, results):
    ssid, capture, wordlist = params
    ssid = ssid.strip()
    capture = capture.strip()
    wordlist = wordlist.strip() or WIFI_WORDLIST
    results.append("[+] Brute WiFi — проверка WPA handshake по словарю")
    results.append(f"# SSID: {ssid or '(не указан)'}")
    results.append(f"# файл захвата: {capture or '(не указан)'}")
    results.append(f"# словарь: {wordlist}")
    if not wordlist or not os.path.exists(wordlist):
        results.append("# файл словаря не найден")
        return
    if not capture or not os.path.exists(capture):
        results.append("# файл захвата (.cap / .hccapx) не найден")
        return
    if shutil.which("aircrack-ng"):
        results.append("# запуск aircrack-ng")
        cmd = ["aircrack-ng", "-w", wordlist, capture] + (["-e", ssid] if ssid else [])
        try:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            for line in proc.stdout:
                line = line.rstrip()
                if line.strip():
                    results.append("  " + line[:110])
                    if len(results) > 2000:
                        results[:] = results[-1500:]
            proc.wait()
            results.append(f"# aircrack-ng завершил работу с кодом {proc.returncode}")
        except Exception as e:
            results.append(f"# ошибка: {e}")
        return
    if shutil.which("hashcat"):
        results.append("# aircrack-ng не найден, пробуем hashcat")
        out = capture + ".hccapx"
        if not os.path.exists(out) and shutil.which("cap2hccapx"):
            subprocess.run(["cap2hccapx", capture, out], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(out):
            cmd = ["hashcat", "-m", "2500", out, wordlist, "--force"]
            try:
                proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                for line in proc.stdout:
                    line = line.rstrip()
                    if line.strip():
                        results.append("  " + line[:110])
                proc.wait()
                results.append(f"# hashcat завершил работу с кодом {proc.returncode}")
            except Exception as e:
                results.append(f"# ошибка: {e}")
        else:
            results.append("# нет .hccapx; установите cap2hccapx или укажите готовый .hccapx")
        return
    results.append("# ни aircrack-ng, ни hashcat не найдены в системе")
    results.append("# потоковое чтение словаря (до 10 сек):")
    tried = 0
    start = time.time()
    try:
        with open(wordlist, "r", errors="ignore") as f:
            for line in f:
                if not line.strip():
                    continue
                tried += 1
                if tried % 500000 == 0:
                    results.append(f"# обработано {tried:,} паролей ({time.time() - start:.1f}с)")
                if time.time() - start > 10:
                    results.append("# достигнут лимит времени (10с)")
                    break
    except Exception as e:
        results.append(f"# ошибка чтения словаря: {e}")
    results.append(f"# всего обработано паролей: {tried:,}")


def tool_vuln_scanners(target_inputs, results):
    target, mode_text, ports_input = target_inputs
    host = target.strip()
    if "://" in host:
        host = urllib.parse.urlparse(host).hostname or host
    if ":" in host:
        host = host.split(":")[0]
    try:
        ip = socket.gethostbyname(host)
        results.append(f"[+] Сканирование {host} ({ip})")
    except Exception as e:
        results.append(f"# ошибка DNS: {e}"); return

    max_limit = 60000
    if mode_text.strip() == "1":
        ports = []
        for p in ports_input.replace(";", ",").split(","):
            p = p.strip()
            if p.isdigit() and 1 <= int(p) <= 65535 and int(p) not in ports:
                ports.append(int(p))
        if not ports:
            ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389, 8080]
    else:
        try:
            cnt = int(ports_input.strip())
            if cnt <= 0:
                cnt = 1000
        except ValueError:
            cnt = 1000
        if cnt > max_limit:
            results.append(f"# лимит уменьшен с {cnt} до {max_limit}")
            cnt = max_limit
        ports = list(range(1, cnt + 1))

    q = Queue()
    for p in ports:
        q.put(p)
    open_ports = []
    lock = threading.Lock()
    total = len(ports)
    checked = [0]

    def worker():
        while not q.empty():
            port = q.get()
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.2)
                if s.connect_ex((ip, port)) == 0:
                    try:
                        s.sendall(b"\r\n")
                        banner = s.recv(256).decode(errors="replace").strip().replace("\r", " ").replace("\n", " ")
                    except Exception:
                        banner = ""
                    with lock:
                        open_ports.append(port)
                        results.append(f"[+] {port}/tcp OPEN  {banner[:60]}")
                s.close()
            except Exception:
                pass
            with lock:
                checked[0] += 1
                if checked[0] % 250 == 0 or checked[0] == total:
                    state["tool_status"] = f"Проверено портов: {checked[0]}/{total}"
            q.task_done()

    ts = [threading.Thread(target=worker, daemon=True) for _ in range(min(100, max(1, total)))]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    if not open_ports:
        results.append("# открытые порты не найдены")
    results.append(f"# готово — открытых портов: {len(open_ports)}")


def tool_ddos(target_and_port, results):
    target, port_text = target_and_port
    mode = "tcp"
    host = target.strip()
    if "://" in host:
        host = urllib.parse.urlparse(host).hostname or host
    if ":" in host and not port_text.strip():
        h_part, p_part = host.rsplit(":", 1)
        host = h_part
        port_text = p_part
    try:
        port = int(port_text.strip())
        if not 1 <= port <= 65535:
            raise ValueError
    except ValueError:
        port = 80
        results.append("# порт не указан или некорректен, используется 80")

    results.append(f"[+] DoS генератор: {host}")
    results.append(f"# режим: {mode}  хост: {host}  порт: {port}")
    threads = 200
    duration = 15
    results.append(f"# потоков: {threads}  длительность: {duration}с")
    stats = {"ok": 0, "err": 0, "running": True}
    lock = threading.Lock()

    def worker():
        endt = time.time() + duration
        while time.time() < endt and stats["running"]:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(2)
                s.connect((host, port))
                s.sendall(b"GET / HTTP/1.0\r\n\r\n")
                s.close()
                with lock:
                    stats["ok"] += 1
            except Exception:
                with lock:
                    stats["err"] += 1

    ts = []
    for _ in range(threads):
        t = threading.Thread(target=worker, daemon=True)
        t.start()
        ts.append(t)
    start = time.time()
    while time.time() - start < duration:
        time.sleep(1)
        elapsed = time.time() - start
        rps = stats["ok"] / elapsed if elapsed else 0
        state["tool_status"] = f"ok={stats['ok']} err={stats['err']} rps={rps:.0f} t={elapsed:.0f}/{duration}с"
        state["tool_results"] = [
            f"[+] DoS генератор: {host}",
            f"# режим: {mode}  хост: {host}  порт: {port}",
            f"# потоков: {threads}  длительность: {duration}с",
            f"# прошло: {elapsed:.0f}/{duration}с",
            f"# успешно: {stats['ok']}  ошибок: {stats['err']}",
            f"# rps: {rps:.0f}",
        ]
    stats["running"] = False
    for t in ts:
        t.join(timeout=2)
    dur = time.time() - start
    results.clear()
    results.append(f"[+] DoS генератор: {host}")
    results.append(f"# режим: {mode}  хост: {host}  порт: {port}")
    results.append(f"# потоков: {threads}  длительность: {duration}с")
    results.append(f"# фактическая длительность: {dur:.1f}с")
    results.append(f"# успешных запросов: {stats['ok']}")
    results.append(f"# ошибок: {stats['err']}")
    results.append(f"# средний rps: {(stats['ok'] / dur if dur else 0):.1f}")

def tool_public_ip_lookup(results):
    results.append("[+] Внешний IP и метаданные сети")
    try:
        req = urllib.request.Request("https://api.ipify.org?format=json", headers={"User-Agent": "fsosiety-mod/1.0"})
        with urllib.request.urlopen(req, timeout=6) as r:
            ip = json.loads(r.read().decode("utf-8", errors="replace")).get("ip", "")
        if not ip:
            results.append("# сервис не вернул внешний IP")
            return
        results.append(f"[+] внешний IP: {ip}")
        req2 = urllib.request.Request(f"https://ipwho.is/{urllib.parse.quote(ip)}", headers={"User-Agent": "fsosiety-mod/1.0"})
        with urllib.request.urlopen(req2, timeout=7) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
        if not data.get("success", True):
            results.append(f"# метаданные: {data.get('message', 'недоступны')}")
            return
        for key in ("type", "continent", "country", "region", "city", "connection"):
            val = data.get(key)
            if key == "connection" and isinstance(val, dict):
                val = ", ".join(str(val.get(x, "")) for x in ("isp", "org", "asn") if val.get(x))
            if val:
                results.append(f"  {key}: {val}")
    except Exception as e:
        results.append(f"# ошибка запроса: {e}")


def tool_people_username(target, results):
    tool_sherlock(target, results)


def tool_discord_lookup_by_id(target, results):
    from datetime import datetime, timezone
    uid = target.strip()
    if not uid.isascii() or not uid.isdigit() or not 17 <= len(uid) <= 20:
        results.append("# введите корректный Discord User ID (17–20 цифр)"); return
    sf = int(uid)
    if sf <= 0 or sf >= 2 ** 64:
        results.append("# некорректный Discord Snowflake ID"); return
    ts_ms = (sf >> 22) + 1420070400000
    created = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc)
    worker_id = (sf >> 17) & 0x1F
    process_id = (sf >> 12) & 0x1F
    increment = sf & 0xFFF
    default_avatar = (sf >> 22) % 6
    results.append("[+] Информация о Discord ID")
    results.append(f"  User ID: {uid}")
    results.append(f"  Создан (UTC): {created:%Y-%m-%d %H:%M:%S.%f}"[:-3] + " UTC")
    results.append(f"  Индекс дефолтного аватара: {default_avatar}")
    results.append(f"  Snowflake worker: {worker_id}")
    results.append(f"  Snowflake process: {process_id}")
    results.append(f"  Snowflake increment: {increment}")
    results.append(f"  Ссылка: https://discord.com/users/{uid}")


def tool_creds_breaches(target, results):
    email = target.strip()
    results.append(f"[+] Проверка утечек и хэшей: {email}")
    if not email or "@" not in email:
        results.append("# введите корректный email-адрес")
        return
    hibp_key = os.getenv("HIBP_API_KEY", "")
    if hibp_key:
        try:
            req = urllib.request.Request(
                f"https://haveibeenpwned.com/api/v3/breachedaccount/{urllib.parse.quote(email)}",
                headers={"hibp-api-key": hibp_key, "User-Agent": "fsosiety-mod"}
            )
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode("utf-8", errors="replace"))
                results.append(f"[+] найдено утечек: {len(data)}")
                for b in data[:20]:
                    results.append(f"  - {b.get('Name')} ({b.get('BreachDate')})")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                results.append("[+] утечек не найдено (HIBP)")
            else:
                results.append(f"# HIBP HTTP {e.code}")
        except Exception as e:
            results.append(f"# ошибка HIBP: {e}")
    else:
        results.append("# HIBP_API_KEY не задан — запрос к HIBP пропущен")
    grav = hashlib.md5(email.lower().encode("utf-8")).hexdigest()
    results.append(f"# Gravatar MD5 хэш: {grav}")


def tool_virustotal(target, results):
    key = get_api_key("virustotal")
    if not key:
        results.append("# ключ API пуст — укажите virustotal в api_keys.json"); return
    t = target.strip()
    if t.startswith("http"):
        url_id = base64.urlsafe_b64encode(t.encode()).decode().rstrip("=")
        endpoint = f"https://www.virustotal.com/api/v3/urls/{url_id}"
    elif "." in t and not t.replace(".", "").isdigit():
        endpoint = f"https://www.virustotal.com/api/v3/domains/{t}"
    else:
        endpoint = f"https://www.virustotal.com/api/v3/ip_addresses/{t}"
    req = urllib.request.Request(endpoint, headers={"x-apikey": key})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            attrs = json.loads(r.read()).get("data", {}).get("attributes", {})
            if "reputation" in attrs:
                results.append(f"[+] репутация: {attrs.get('reputation')}")
            stats = attrs.get("last_analysis_stats", {})
            for k, v in stats.items():
                results.append(f"  {k}: {v}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_abstract_email(target, results):
    key = get_api_key("abstract_email")
    if not key: results.append("# ключ API пуст"); return
    try:
        with urllib.request.urlopen(f"https://emailvalidation.abstractapi.com/v1/?api_key={key}&email={urllib.parse.quote(target)}", timeout=8) as r:
            data = json.loads(r.read())
            for k, v in data.items(): results.append(f"  {k}: {v}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_abuseipdb(target, results):
    key = get_api_key("abuseipdb")
    if not key: results.append("# ключ API пуст"); return
    req = urllib.request.Request(f"https://api.abuseipdb.com/api/v2/check?ipAddress={urllib.parse.quote(target)}&maxAgeInDays=90", headers={"Key": key, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read()).get("data", {})
            for k, v in data.items(): results.append(f"  {k}: {v}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_urlscan(target, results):
    key = get_api_key("urlscan")
    headers = {"Content-Type": "application/json"}
    if key: headers["API-Key"] = key
    req = urllib.request.Request("https://urlscan.io/api/v1/scan/", data=json.dumps({"url": target, "visibility": "public"}).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read())
            results.append(f"[+] результат: {data.get('result')}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_numverify(target, results):
    key = get_api_key("numverify")
    if not key: results.append("# ключ API пуст"); return
    try:
        with urllib.request.urlopen(f"https://apilayer.net/api/validate?access_key={urllib.parse.quote(key)}&number={urllib.parse.quote(target)}", timeout=8) as r:
            for k, v in json.loads(r.read()).items(): results.append(f"  {k}: {v}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_local_network_info(results):
    import platform
    hostname = socket.gethostname()
    results.append("[+] Информация о локальной сети")
    results.append(f"# имя хоста: {hostname}")
    results.append(f"# система: {platform.system()} {platform.release()}")
    seen = set()
    try:
        for item in socket.getaddrinfo(hostname, None, type=socket.SOCK_STREAM):
            addr = item[4][0]
            if addr not in seen:
                seen.add(addr)
                results.append(f"  адрес: {addr}")
    except OSError as e:
        results.append(f"# поиск адресов: {e}")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as p:
            p.connect(("192.0.2.1", 80))
            results.append(f"  исходящий IPv4: {p.getsockname()[0]}")
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_tcp_latency(target, results):
    raw = target.strip()
    host, port_text = (raw.rsplit(":", 1) if ":" in raw else (raw, "443"))
    try:
        port = int(port_text)
        if not 1 <= port <= 65535:
            raise ValueError("порт должен быть от 1 до 65535")
    except ValueError as e:
        results.append(f"# некорректный порт: {e}"); return
    results.append(f"[+] Замер TCP-задержки: {host}:{port}")
    started = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=4):
            elapsed = (time.perf_counter() - started) * 1000
        results.append(f"[+] {host}:{port} рукопожатие: {elapsed:.1f} мс")
    except Exception as e:
        results.append(f"# сбой подключения: {e}")


def _normalize_domain(value):
    c = value.strip()
    if "://" in c:
        c = urllib.parse.urlparse(c).hostname or ""
    c = c.rstrip(".").lower()
    if not c or any(ch.isspace() for ch in c):
        raise ValueError("введите корректное доменное имя")
    return c


def tool_domain_dns(target, results):
    domain = _normalize_domain(target)
    tool_dns_record_lookup(domain, results)
    tool_rdap_domain(domain, results)


def tool_http_security_headers(target, results):
    url = target.strip() if "://" in target else "https://" + target.strip()
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            results.append(f"[+] HTTP {r.status} — {url}")
            for h in ("Strict-Transport-Security", "Content-Security-Policy", "X-Content-Type-Options", "X-Frame-Options", "Referrer-Policy", "Permissions-Policy"):
                results.append(f"  {h}: {r.headers.get(h, 'отсутствует')}")
    except Exception as e:
        results.append(f"# сбой: {e}")


def tool_rdap_domain(target, results):
    domain = _normalize_domain(target)
    try:
        with urllib.request.urlopen(f"https://rdap.org/domain/{urllib.parse.quote(domain)}", timeout=10) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
        if data.get("handle"):
            results.append(f"# handle: {data.get('handle')}")
        for ev in data.get("events", []):
            results.append(f"  {ev.get('eventAction')}: {ev.get('eventDate')}")
        for ns in [x.get("ldhName") for x in data.get("nameservers", []) if x.get("ldhName")][:12]:
            results.append(f"  NS: {ns}")
    except Exception as e:
        results.append(f"# ошибка RDAP: {e}")


def tool_spf_dmarc_audit(target, results):
    domain = _normalize_domain(target)
    try:
        import dns.resolver
        for name, label in ((domain, "SPF"), (f"_dmarc.{domain}", "DMARC")):
            try:
                ans = dns.resolver.resolve(name, "TXT", lifetime=4)
                for r in ans: results.append(f"[+] {label}: {str(r)[:180]}")
            except Exception as e:
                results.append(f"[!] {label}: {type(e).__name__}")
    except ImportError:
        results.append("# dnspython не установлен")


def tool_traceroute(target, results):
    import platform
    host = target.strip()
    if not host or any(c.isspace() for c in host):
        results.append("# введите корректный хост или IP"); return
    system = platform.system().lower()
    if system == "windows":
        cmd = ["tracert", "-d", "-h", "12", "-w", "1000", host]
    elif shutil.which("traceroute"):
        cmd = ["traceroute", "-m", "12", "-w", "1", host]
    elif shutil.which("tracepath"):
        cmd = ["tracepath", "-m", "12", host]
    else:
        results.append("# утилита traceroute/tracepath не найдена"); return
    results.append(f"[+] Трассировка маршрута до {host}")
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
        for line in (proc.stdout or proc.stderr).splitlines()[:20]:
            if line.strip():
                results.append(line[:110])
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_gateway_discovery(results):
    import platform
    system = platform.system().lower()
    results.append("[+] Поиск шлюза по умолчанию")
    try:
        if system == "windows":
            out = subprocess.run(["ipconfig"], capture_output=True, text=True, timeout=5).stdout
            found = [l.strip() for l in out.splitlines() if "Gateway" in l or "шлюз" in l.lower()]
            results.extend(found or ["# шлюз не найден в выводе ipconfig"])
        elif system == "darwin":
            out = subprocess.run(["route", "-n", "get", "default"], capture_output=True, text=True, timeout=5).stdout
            found = [l.strip() for l in out.splitlines() if "gateway:" in l]
            results.extend(found or ["# шлюз не найден"])
        else:
            found = []
            with open("/proc/net/route", encoding="utf-8") as rf:
                next(rf, None)
                for line in rf:
                    fields = line.split()
                    if len(fields) > 2 and fields[1] == "00000000":
                        gw = socket.inet_ntoa(bytes.fromhex(fields[2])[::-1])
                        found.append(f"[+] интерфейс {fields[0]} — шлюз {gw}")
            results.extend(found or ["# шлюз по умолчанию не найден"])
    except Exception as e:
        results.append(f"# ошибка: {e}")


def tool_dnssec_check(target, results):
    try:
        import dns.resolver
        domain = _normalize_domain(target)
        for rt in ("DNSKEY", "DS"):
            try:
                ans = list(dns.resolver.resolve(domain, rt, lifetime=5))
                results.append(f"[+] {rt}: записей — {len(ans)}")
                for rec in ans[:8]:
                    results.append("  " + str(rec)[:105])
            except Exception as e:
                results.append(f"[!] {rt}: {type(e).__name__}")
    except ImportError:
        results.append("# dnspython не установлен")


def tool_tls_certificate_inspector(target, results):
    raw = target.strip()
    host, port = (raw.rsplit(":", 1) if ":" in raw else (raw, "443"))
    try:
        p = int(port)
        if not 1 <= p <= 65535:
            raise ValueError
    except ValueError:
        results.append("# некорректный порт"); return
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, p), timeout=5) as s:
            with ctx.wrap_socket(s, server_hostname=host) as tls:
                cert = tls.getpeercert()
                results.append(f"[+] TLS {tls.version()} | Действителен до: {cert.get('notAfter')}")
                if cert.get("subject"):
                    results.append(f"  subject: {cert.get('subject')}")
                if cert.get("issuer"):
                    results.append(f"  issuer: {cert.get('issuer')}")
                for kind, val in cert.get("subjectAltName", ())[:10]:
                    results.append(f"  SAN {kind}: {val}")
    except Exception as e:
        results.append(f"# сбой: {e}")


def tool_certificate_transparency(target, results):
    domain = _normalize_domain(target)
    try:
        with urllib.request.urlopen(f"https://crt.sh/?q=%25.{urllib.parse.quote(domain)}&output=json", timeout=12) as r:
            data = json.loads(r.read().decode("utf-8", errors="replace"))
        unique = {}
        for item in data:
            for n in item.get("name_value", "").splitlines():
                n = n.strip().lower().lstrip("*.")
                if n == domain or n.endswith("." + domain):
                    unique[n] = item.get("not_before", "")
        results.append(f"[+] Найдено имён: {len(unique)}")
        for n, dt in sorted(unique.items())[:100]:
            results.append(f"  {n}  (дата: {dt or 'неизвестно'})")
    except Exception as e:
        results.append(f"# сбой: {e}")


def tool_dns_record_lookup(target, results):
    domain = _normalize_domain(target)
    try:
        import dns.resolver
        for rt in ("A", "AAAA", "MX", "NS", "TXT"):
            try:
                for a in dns.resolver.resolve(domain, rt, lifetime=4):
                    results.append(f"  {rt}: {str(a)[:150]}")
            except Exception:
                pass
    except ImportError:
        results.append("# dnspython не установлен")


def tool_http_reachability(target, results):
    url = target.strip() if "://" in target else "https://" + target.strip()
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            results.append(f"[+] HTTP {r.status} за {(time.perf_counter()-t0)*1000:.1f} мс")
            results.append(f"# финальный URL: {r.geturl()[:180]}")
    except Exception as e:
        results.append(f"# сбой: {e}")


def tool_tcp_port_check(target, results):
    host, port = target.strip().rsplit(":", 1) if ":" in target else (target.strip(), "443")
    try:
        p = int(port)
        if not 1 <= p <= 65535:
            raise ValueError
    except ValueError:
        results.append("# введите хост:порт с портом от 1 до 65535"); return
    try:
        with socket.create_connection((host, p), timeout=3):
            results.append(f"[+] {host}:{p} OPEN")
    except Exception as e:
        results.append(f"[!] {host}:{p} CLOSED ({e})")


def make_runner(tool_name):
    def runner(results):
        prompts = {
            "Network Scan": ("Целевая подсеть/IP (например, 192.168.1.0/24):", "network_scan"),
            "Stress Testing": ("Целевой URL или хост:", "stress"),
            "Netcat / Socat": ("хост:порт (например, example.com:80):", "netcat"),
            "TCP Latency Probe": ("Хост или хост:порт:", "tcp_latency"),
            "Traceroute": ("Хост или домен:", "traceroute"),
            "DNSSEC Check": ("Домен:", "dnssec"),
            "TLS Certificate Inspector": ("Хост или хост:порт:", "tls_inspector"),
            "DNS Record Lookup": ("Домен:", "dns_records"),
            "HTTP Reachability": ("URL сайта или домен:", "http_reachability"),
            "TCP Port Check": ("Хост:порт:", "tcp_port_check"),
            "Sherlock Username Search": ("Ник для поиска по соцсетям:", "sherlock"),
            "Domain / DNS / Web Infra": ("Домен:", "domain"),
            "People / Username / Social": ("Ник:", "people"),
            "Discord Lookup by ID": ("Discord User ID (17–20 цифр):", "discord_lookup"),
            "Creds & Breaches": ("Email адрес:", "creds"),
            "VirusTotal": ("URL / IP / домен:", "virustotal"),
            "Abstract Email": ("Email:", "abstract"),
            "AbuseIPDB": ("IP адрес:", "abuseipdb"),
            "URLScan": ("URL:", "urlscan"),
            "HTTP Security Headers": ("URL сайта или домен:", "http_headers"),
            "RDAP Domain Lookup": ("Домен:", "rdap"),
            "SPF / DMARC Audit": ("Домен:", "spf_dmarc"),
            "NumVerify": ("Номер телефона:", "numverify"),
            "Certificate Transparency": ("Домен:", "certificate_transparency"),
        }
        if tool_name in prompts:
            p, k = prompts[tool_name]
            state["input_prompt"] = p
            state["input_active"] = True
            state["_pending"] = (k, results)
            return
        if tool_name == "Device Discovery": tool_device_discovery(results); return
        if tool_name == "Traffic Analysis": tool_traffic_analysis(results); return
        if tool_name == "Local Network Info": tool_local_network_info(results); return
        if tool_name == "Public IP Lookup": tool_public_ip_lookup(results); return
        if tool_name == "Gateway Discovery": tool_gateway_discovery(results); return
        if tool_name == "Brute WiFi":
            state["multi_input"] = True
            state["input_fields"] = [
                ("SSID сети:", ""),
                ("Путь к файлу захвата (.cap/.hccapx):", ""),
                ("Путь к словарю:", WIFI_WORDLIST),
            ]
            state["input_field_idx"] = 0
            state["_pending"] = ("brute_wifi", results); return
        if tool_name == "Vuln Scanners":
            state["multi_input"] = True
            state["input_fields"] = [
                ("Целевой хост/IP:", ""),
                ("Режим (1 = список портов, 2 = диапазон):", "2"),
                ("Порты (напр. 80,443 для 1 или 1000 для 2):", "1000"),
            ]
            state["input_field_idx"] = 0
            state["_pending"] = ("vuln", results); return
        if tool_name == "DDoS Attack":
            state["multi_input"] = True
            state["input_fields"] = [
                ("Целевой URL/IP:", ""),
                ("Порт (напр. 80, 443, 8080):", "80"),
            ]
            state["input_field_idx"] = 0
            state["_pending"] = ("ddos", results); return
            return
    return runner


def dispatch_pending(kind, value, results):
    mapping = {
        "network_scan": tool_network_scan,
        "stress": tool_stress_testing,
        "netcat": tool_netcat_socat,
        "brute_wifi": tool_brute_wifi,
        "vuln": tool_vuln_scanners,
        "ddos": tool_ddos,
        "tcp_latency": tool_tcp_latency,
        "traceroute": tool_traceroute,
        "certificate_transparency": tool_certificate_transparency,
        "dnssec": tool_dnssec_check,
        "tls_inspector": tool_tls_certificate_inspector,
        "dns_records": tool_dns_record_lookup,
        "http_reachability": tool_http_reachability,
        "tcp_port_check": tool_tcp_port_check,
        "http_headers": tool_http_security_headers,
        "rdap": tool_rdap_domain,
        "spf_dmarc": tool_spf_dmarc_audit,
        "domain": tool_domain_dns,
        "sherlock": tool_sherlock,
        "people": tool_people_username,
        "discord_lookup": tool_discord_lookup_by_id,
        "creds": tool_creds_breaches,
        "virustotal": tool_virustotal,
        "abstract": tool_abstract_email,
        "abuseipdb": tool_abuseipdb,
        "urlscan": tool_urlscan,
        "numverify": tool_numverify,
    }
    if kind in mapping:
        mapping[kind](value, results)


def start_tool(tool_name):
    state["tool"] = tool_name
    state["tool_done"] = False
    state["tool_results"] = []
    state["tool_status"] = ""
    state["scroll"] = 0
    state["input_active"] = False
    state["input_value"] = ""
    state["multi_input"] = False
    state["input_fields"] = []
    state["input_field_idx"] = 0
    state["_pending"] = None
    runner = make_runner(tool_name)
    def worker():
        try:
            runner(state["tool_results"])
        except Exception as e:
            state["tool_results"].append(f"# ошибка: {e}")
        if not state["input_active"] and not state["multi_input"]:
            state["tool_done"] = True
    t = threading.Thread(target=worker, daemon=True)
    state["running_thread"] = t
    t.start()


def run_util(name, inp):
    try:
        if name == "Base64 Encode": return base64.b64encode(inp.encode()).decode()
        if name == "Base64 Decode": return base64.b64decode(inp.encode(), validate=True).decode(errors="replace")
        if name == "Base32 Encode": return base64.b32encode(inp.encode()).decode()
        if name == "Base32 Decode": return base64.b32decode(inp.encode()).decode(errors="replace")
        if name == "Hex Encode": return inp.encode().hex()
        if name == "Hex Decode": return bytes.fromhex(inp.strip()).decode(errors="replace")
        if name == "URL Encode": return urllib.parse.quote(inp)
        if name == "URL Decode": return urllib.parse.unquote(inp)
        if name == "MD5 Hash": return hashlib.md5(inp.encode()).hexdigest()
        if name == "SHA256 Hash": return hashlib.sha256(inp.encode()).hexdigest()
        if name == "ROT13":
            import codecs; return codecs.encode(inp, "rot13")
        if name == "Reverse String": return inp[::-1]
        if name == "Password Strength":
            score = sum([len(inp) >= 8, len(inp) >= 12, any(c.isdigit() for c in inp),
                         any(c.isupper() for c in inp), any(c.islower() for c in inp), any(not c.isalnum() for c in inp)])
            labels = ["очень слабый", "слабый", "средний", "хороший", "надёжный", "очень надёжный"]
            return f"оценка {score}/6 — {labels[min(score, 5)]}"
        if name == "Char / Word Count":
            return f"символов={len(inp)}  слов={len(inp.split())}  строк={inp.count(chr(10)) + (1 if inp else 0)}"
    except Exception as e:
        return f"ошибка: {e}"
    return ""


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("fsosiety mod by mr.larper")
    clock = pygame.time.Clock()
    fonts = (pygame.font.SysFont("couriernew", 16, bold=True),
             pygame.font.SysFont("couriernew", 22, bold=True),
             pygame.font.SysFont("couriernew", 13))

    boot_intro(screen, clock)

    running = True
    apply_theme()
    while running:
        update_theme_colors()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state["mode"] == "hud" and pygame.Rect(16, 12, 165, 30).collidepoint(event.pos):
                    state["mode"] = "settings"
                elif state["mode"] == "credits" and pygame.Rect(180, 282, WIDTH - 360, 48).collidepoint(event.pos):
                    webbrowser.open("https://www.tiktok.com/@eliottaldersonn")
            elif event.type == pygame.KEYDOWN:
                if state["mode"] == "hud":
                    if event.key == pygame.K_f:
                        state["mode"] = "settings"
                    elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                        running = False
                    elif event.key == pygame.K_TAB:
                        state["panel"] = (state["panel"] + 1) % 3
                        state["sel"] = 0
                    elif event.key == pygame.K_UP and state["panel"] in (0, 1):
                        state["sel"] = max(0, state["sel"] - 1)
                    elif event.key == pygame.K_DOWN and state["panel"] in (0, 1):
                        cur_list = NETWORK_TOOLS if state["panel"] == 0 else OSINT_TOOLS
                        state["sel"] = min(len(cur_list) - 1, state["sel"] + 1)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        if state["panel"] == 2:
                            state["mode"] = "utils_menu"
                        else:
                            cur_list = NETWORK_TOOLS if state["panel"] == 0 else OSINT_TOOLS
                            start_tool(cur_list[state["sel"]][0])
                            state["mode"] = "tool"
                elif state["mode"] == "settings":
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        state["mode"] = "hud"
                    elif event.key == pygame.K_UP:
                        state["settings_sel"] = (state["settings_sel"] - 1) % 3
                    elif event.key == pygame.K_DOWN:
                        state["settings_sel"] = (state["settings_sel"] + 1) % 3
                    elif event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_KP_ENTER):
                        if state["settings_sel"] == 0:
                            tn = list(THEMES)
                            state["theme"] = tn[(tn.index(state["theme"]) + (-1 if event.key == pygame.K_LEFT else 1)) % len(tn)]
                            apply_theme()
                        elif state["settings_sel"] == 1:
                            state["language"] = LANGUAGES[(LANGUAGES.index(state["language"]) + (-1 if event.key == pygame.K_LEFT else 1)) % len(LANGUAGES)]
                        else:
                            state["mode"] = "credits"
                elif state["mode"] == "credits":
                    if event.key in (pygame.K_ESCAPE, pygame.K_q, pygame.K_RETURN, pygame.K_KP_ENTER):
                        state["mode"] = "settings"
                elif state["mode"] == "tool":
                    if state["multi_input"]:
                        if event.key == pygame.K_ESCAPE:
                            state["multi_input"] = False; state["mode"] = "hud"
                        elif event.key == pygame.K_TAB:
                            state["input_field_idx"] = (state["input_field_idx"] + 1) % len(state["input_fields"])
                        elif event.key == pygame.K_RETURN:
                            if state["input_field_idx"] == len(state["input_fields"]) - 1:
                                vals = [v for _, v in state["input_fields"]]
                                state["multi_input"] = False
                                pending = state["_pending"]
                                def worker():
                                    try: dispatch_pending(pending[0], tuple(vals), state["tool_results"])
                                    except Exception as e: state["tool_results"].append(f"# ошибка: {e}")
                                    state["tool_done"] = True
                                threading.Thread(target=worker, daemon=True).start()
                            else:
                                state["input_field_idx"] += 1
                        elif event.key == pygame.K_BACKSPACE:
                            i = state["input_field_idx"]
                            state["input_fields"][i] = (state["input_fields"][i][0], state["input_fields"][i][1][:-1])
                        elif event.unicode and event.unicode.isprintable():
                            i = state["input_field_idx"]
                            state["input_fields"][i] = (state["input_fields"][i][0], state["input_fields"][i][1] + event.unicode)
                    elif state["input_active"]:
                        if event.key == pygame.K_ESCAPE:
                            state["input_active"] = False; state["mode"] = "hud"
                        elif event.key == pygame.K_RETURN:
                            val = state["input_value"].strip()
                            state["input_active"] = False
                            pending = state["_pending"]
                            def worker():
                                try: dispatch_pending(pending[0], val, state["tool_results"])
                                except Exception as e: state["tool_results"].append(f"# ошибка: {e}")
                                state["tool_done"] = True
                            threading.Thread(target=worker, daemon=True).start()
                        elif event.key == pygame.K_BACKSPACE:
                            state["input_value"] = state["input_value"][:-1]
                        elif event.unicode and event.unicode.isprintable():
                            state["input_value"] += event.unicode
                    else:
                        if event.key in (pygame.K_ESCAPE, pygame.K_q): state["mode"] = "hud"
                        elif event.key == pygame.K_UP: state["scroll"] = max(0, state["scroll"] - 1)
                        elif event.key == pygame.K_DOWN: state["scroll"] = min(max(0, len(state["tool_results"]) - 27), state["scroll"] + 1)
                elif state["mode"] == "utils_menu":
                    if event.key in (pygame.K_ESCAPE, pygame.K_q): state["mode"] = "hud"
                    elif event.key == pygame.K_UP: state["util_sel"] = max(0, state["util_sel"] - 1)
                    elif event.key == pygame.K_DOWN: state["util_sel"] = min(len(UTILITIES) - 1, state["util_sel"] + 1)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        state["util_input"] = ""; state["util_output"] = ""; state["util_ran"] = False; state["mode"] = "util_run"
                elif state["mode"] == "util_run":
                    if event.key in (pygame.K_ESCAPE, pygame.K_q): state["mode"] = "utils_menu"
                    elif event.key == pygame.K_RETURN:
                        state["util_output"] = run_util(UTILITIES[state["util_sel"]][0], state["util_input"]); state["util_ran"] = True
                    elif event.key == pygame.K_BACKSPACE: state["util_input"] = state["util_input"][:-1]
                    elif event.unicode and event.unicode.isprintable(): state["util_input"] += event.unicode

        if state["mode"] == "tool" and not state["input_active"] and not state["multi_input"]:
            if state["running_thread"] and not state["running_thread"].is_alive() and not state["tool_done"] and state["_pending"] is None:
                state["tool_done"] = True

        if state["mode"] == "hud": draw_hud(screen, fonts)
        elif state["mode"] == "settings": draw_settings(screen, fonts)
        elif state["mode"] == "credits": draw_credits(screen, fonts)
        elif state["mode"] == "tool": draw_tool(screen, fonts, state["tool"])
        elif state["mode"] == "utils_menu": draw_utils_menu(screen, fonts)
        elif state["mode"] == "util_run": draw_util_run(screen, fonts)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
