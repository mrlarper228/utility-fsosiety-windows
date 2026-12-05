# -*- coding: utf-8 -*-
import os
import json
import shutil
import subprocess
import platform
import pygame
import runtime as rt

MAX_HISTORY = 500


def init_clipboard() -> None:
    try:
        if not pygame.scrap.get_init():
            pygame.scrap.init()
    except Exception:
        pass


def copy_to_clipboard(text: str) -> bool:
    if not text:
        return False
    ok = False
    try:
        init_clipboard()
        if pygame.scrap.get_init():
            pygame.scrap.put(pygame.SCRAP_TEXT, text.encode("utf-8"))
            ok = True
    except Exception:
        pass
    try:
        if platform.system().lower() == "windows":
            subprocess.run(["clip"], input=text.encode("utf-16le"), check=True, timeout=2)
            ok = True
        elif os.environ.get("WAYLAND_DISPLAY") and shutil.which("wl-copy"):
            subprocess.run(["wl-copy"], input=text.encode("utf-8"), check=True, timeout=2)
            ok = True
        elif shutil.which("xclip"):
            subprocess.run(["xclip", "-selection", "clipboard"], input=text.encode("utf-8"), check=True, timeout=2)
            ok = True
        elif shutil.which("xsel"):
            subprocess.run(["xsel", "--clipboard", "--input"], input=text.encode("utf-8"), check=True, timeout=2)
            ok = True
    except Exception:
        pass
    return ok


def paste_from_clipboard() -> str:
    try:
        if platform.system().lower() == "windows":
            p = subprocess.run(
                ["powershell", "-NoProfile", "-Command", "Get-Clipboard"],
                capture_output=True, text=True, timeout=2
            )
            if p.returncode == 0 and p.stdout:
                return p.stdout.rstrip("\r\n")
        elif os.environ.get("WAYLAND_DISPLAY") and shutil.which("wl-paste"):
            p = subprocess.run(["wl-paste", "--no-newline"], capture_output=True, text=True, timeout=2)
            if p.returncode == 0:
                return p.stdout
        elif shutil.which("xclip"):
            p = subprocess.run(["xclip", "-selection", "clipboard", "-o"], capture_output=True, text=True, timeout=2)
            if p.returncode == 0:
                return p.stdout
        elif shutil.which("xsel"):
            p = subprocess.run(["xsel", "--clipboard", "--output"], capture_output=True, text=True, timeout=2)
            if p.returncode == 0:
                return p.stdout
    except Exception:
        pass
    try:
        init_clipboard()
        if pygame.scrap.get_init():
            raw = pygame.scrap.get(pygame.SCRAP_TEXT)
            if raw:
                return raw.decode("utf-8", errors="ignore").rstrip("\x00\r\n")
    except Exception:
        pass
    return ""


def load_history() -> None:
    rt.state["cmd_history_by_tool"] = {}
    rt.state["cmd_history"] = []
    if not os.path.isfile(rt.HISTORY_FILE):
        return
    try:
        with open(rt.HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            cleaned_map = {}
            for k, v in data.items():
                if isinstance(v, list):
                    cleaned_map[str(k)] = [str(x) for x in v if str(x).strip()][-MAX_HISTORY:]
            rt.state["cmd_history_by_tool"] = cleaned_map
        elif isinstance(data, list):
            rt.state["cmd_history"] = [str(x) for x in data if str(x).strip()][-MAX_HISTORY:]
            rt.state["cmd_history_by_tool"]["_global"] = list(rt.state["cmd_history"])
    except (OSError, json.JSONDecodeError):
        rt.state["cmd_history_by_tool"] = {}


def save_history() -> None:
    try:
        with open(rt.HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(rt.state.get("cmd_history_by_tool", {}), f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def _get_scope_history(scope: str = "_global") -> list:
    by_tool = rt.state.setdefault("cmd_history_by_tool", {})
    key = scope or "_global"
    if key not in by_tool:
        by_tool[key] = []
    return by_tool[key]


def add_history(cmd: str, scope: str = "_global") -> None:
    cleaned = (cmd or "").strip()
    if not cleaned:
        return
    hist = _get_scope_history(scope)
    if not hist or hist[-1] != cleaned:
        hist.append(cleaned)
        if len(hist) > MAX_HISTORY:
            del hist[:-MAX_HISTORY]
        save_history()
    rt.state["history_idx"] = -1
    rt.state["history_draft"] = ""


def reset_history_cursor() -> None:
    rt.state["history_idx"] = -1
    rt.state["history_draft"] = ""


def navigate_history(direction: int, current_text: str, scope: str = "_global") -> str:
    hist = _get_scope_history(scope)
    if not hist:
        return current_text
    idx = rt.state["history_idx"]
    if direction < 0:
        if idx == -1:
            rt.state["history_draft"] = current_text
            idx = len(hist) - 1
        elif idx > 0:
            idx -= 1
        rt.state["history_idx"] = idx
        return hist[idx]
    if idx == -1:
        return current_text
    if idx < len(hist) - 1:
        idx += 1
        rt.state["history_idx"] = idx
        return hist[idx]
    rt.state["history_idx"] = -1
    return rt.state["history_draft"]


def load_aliases() -> None:
    if not os.path.isfile(rt.ALIASES_FILE):
        rt.state["aliases"] = {}
        return
    try:
        with open(rt.ALIASES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            rt.state["aliases"] = {str(k).strip(): str(v).strip() for k, v in data.items() if str(k).strip()}
    except (OSError, json.JSONDecodeError):
        rt.state["aliases"] = {}


def save_aliases() -> None:
    try:
        with open(rt.ALIASES_FILE, "w", encoding="utf-8") as f:
            json.dump(rt.state["aliases"], f, ensure_ascii=False, indent=2)
    except OSError:
        pass


def set_alias(name: str, command: str):
    k, v = (name or "").strip(), (command or "").strip()
    if not k or any(ch.isspace() for ch in k):
        return False, "Имя алиаса не должно быть пустым или содержать пробелы"
    if not v:
        return False, "Значение команды не может быть пустым"
    existed = k in rt.state["aliases"]
    rt.state["aliases"][k] = v
    save_aliases()
    return True, f"Алиас '{k}' {'обновлён' if existed else 'создан'} -> {v}"


def delete_alias(name: str):
    k = (name or "").strip()
    if k in rt.state["aliases"]:
        del rt.state["aliases"][k]
        save_aliases()
        return True, f"Алиас '{k}' удалён"
    return False, f"Алиас '{k}' не найден"


def resolve_alias(text: str) -> str:
    raw = (text or "").strip()
    if not raw:
        return raw
    aliases = rt.state.get("aliases", {})
    if raw in aliases:
        return aliases[raw]
    parts = raw.split(None, 1)
    if parts[0] in aliases:
        rep = aliases[parts[0]]
        return f"{rep} {parts[1]}" if len(parts) > 1 else rep
    return raw
