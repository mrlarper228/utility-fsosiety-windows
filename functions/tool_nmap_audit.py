# -*- coding: utf-8 -*-
import os
import re
import shlex
import shutil
import platform
import subprocess


def find_nmap_binary():
    found = shutil.which("nmap")
    if found:
        return found
    if platform.system().lower() == "windows":
        for path in (
            os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"), "Nmap", "nmap.exe"),
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "Nmap", "nmap.exe"),
        ):
            if os.path.isfile(path):
                return path
    return None


def tool_nmap_audit(raw_input, results):
    nmap_bin = find_nmap_binary()
    if not nmap_bin:
        results.append("[!] Nmap не обнаружен в системе.")
        if platform.system().lower() == "windows":
            results.append("# Установите Nmap: https://nmap.org/download.html (отметьте Add to PATH)")
        else:
            results.append("# Установите Nmap: sudo apt install nmap / sudo pacman -S nmap / sudo dnf install nmap")
        return
    text = (raw_input or "").strip()
    if not text:
        results.append("# Укажите цель и подтверждение. Пример: 127.0.0.1 --confirm")
        return
    try:
        tokens = shlex.split(text)
    except ValueError as e:
        results.append(f"# Ошибка разбора аргументов: {e}")
        return
    confirmed = False
    clean_tokens = []
    for tok in tokens:
        if tok.lower() in ("--confirm", "-y", "yes", "confirm"):
            confirmed = True
        else:
            clean_tokens.append(tok)
    if not clean_tokens:
        results.append("# Не указан целевой хост или подсеть.")
        return
    target = clean_tokens[0]
    if not re.fullmatch(r"[A-Za-z0-9._:/-]+", target):
        results.append("# Некорректный формат цели.")
        return
    allowed_flags = {"-sT", "-sV", "-sn", "-Pn", "-F", "-O", "-A", "-p", "--top-ports", "-T2", "-T3", "-T4"}
    extra_args = []
    i = 1
    while i < len(clean_tokens):
        arg = clean_tokens[i]
        if arg in ("-p", "--top-ports") and i + 1 < len(clean_tokens):
            val = clean_tokens[i + 1]
            if not re.fullmatch(r"[0-9,-]+", val):
                results.append(f"# Недопустимое значение для {arg}: {val}")
                return
            extra_args.extend([arg, val])
            i += 2
        elif arg in allowed_flags:
            extra_args.append(arg)
            i += 1
        else:
            results.append(f"# Неподдерживаемый флаг: {arg}")
            return
    if not extra_args:
        extra_args = ["-sT", "-F"]
    cmd_preview = f"nmap {' '.join(extra_args)} {target}"
    if not confirmed:
        results.append("[!] ТРЕБУЕТСЯ ПОДТВЕРЖДЕНИЕ ПОЛЬЗОВАТЕЛЯ")
        results.append(f"# Команда: {cmd_preview}")
        results.append("# Подтвердите аудит собственной/тестовой системы, добавив --confirm:")
        results.append(f"  {target} {' '.join(extra_args)} --confirm")
        return
    results.append(f"[+] Запуск: {cmd_preview}")
    try:
        proc = subprocess.run([nmap_bin, *extra_args, target], capture_output=True, text=True, timeout=90)
        output = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
        for ln in [x.rstrip() for x in output.splitlines() if x.strip()][:120]:
            results.append(ln[:120])
    except subprocess.TimeoutExpired:
        results.append("# Таймаут Nmap (90с).")
    except Exception as e:
        results.append(f"# Ошибка Nmap: {e}")
