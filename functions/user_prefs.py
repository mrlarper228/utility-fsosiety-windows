# -*- coding: utf-8 -*-
import os
import json
import runtime as rt


def load_user_prefs() -> None:
    prefs_path = getattr(rt, "PREFS_FILE", os.path.join(rt.DATA_DIR, "user_prefs.json"))
    if not os.path.isfile(prefs_path):
        return
    try:
        with open(prefs_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return
    if not isinstance(data, dict):
        return
    theme = data.get("theme")
    if isinstance(theme, str) and theme in rt.THEMES:
        rt.state["theme"] = theme
    lang = data.get("language")
    if isinstance(lang, str) and lang in rt.LANGUAGES:
        rt.state["language"] = lang
    if "dos_threads" in data:
        try:
            rt.set_threads(data["dos_threads"])
        except ValueError:
            pass
    if isinstance(data.get("last_tool_inputs"), dict):
        rt.state["last_tool_inputs"] = {str(k): v for k, v in data["last_tool_inputs"].items()}
    if isinstance(data.get("last_util_input"), str):
        rt.state["util_input"] = data["last_util_input"]
    if isinstance(data.get("util_sel"), int) and 0 <= data["util_sel"] < len(rt.UTILITIES):
        rt.state["util_sel"] = data["util_sel"]
    if isinstance(data.get("panel"), int) and 0 <= data["panel"] <= 2:
        rt.state["panel"] = data["panel"]
    if isinstance(data.get("sel"), int) and data["sel"] >= 0:
        rt.state["sel"] = data["sel"]


def save_user_prefs() -> None:
    prefs_path = getattr(rt, "PREFS_FILE", os.path.join(rt.DATA_DIR, "user_prefs.json"))
    payload = {
        "theme": rt.state.get("theme", "rainbow"),
        "language": rt.state.get("language", "Русский"),
        "dos_threads": rt.threads,
        "panel": rt.state.get("panel", 0),
        "sel": rt.state.get("sel", 0),
        "util_sel": rt.state.get("util_sel", 0),
        "last_util_input": rt.state.get("util_input", ""),
        "last_tool_inputs": rt.state.get("last_tool_inputs", {}),
    }
    try:
        with open(prefs_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
    except OSError:
        pass
