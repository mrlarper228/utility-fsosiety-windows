# -*- coding: utf-8 -*-
import threading
import webbrowser
import pygame
import runtime as rt
from locales import LANGUAGES
from functions.apply_theme import apply_theme
from functions.boot_intro import boot_intro
from functions.dispatch_pending import dispatch_pending
from functions.draw_credits import draw_credits
from functions.draw_hud import draw_hud
from functions.draw_settings import draw_settings
from functions.draw_tool import draw_tool
from functions.draw_util_run import draw_util_run
from functions.draw_utils_menu import draw_utils_menu
from functions.run_util import run_util
from functions.start_tool import start_tool
from functions.update_theme_colors import update_theme_colors
from functions.user_prefs import load_user_prefs, save_user_prefs
from functions.ui_buttons import (
    clear_buttons,
    draw_button,
    draw_arrow_button,
    register_click_zone,
    handle_button_click,
    set_toast,
    draw_toast,
)
from functions.console_helpers import (
    init_clipboard,
    copy_to_clipboard,
    paste_from_clipboard,
    load_history,
    add_history,
    reset_history_cursor,
    navigate_history,
    load_aliases,
    set_alias,
    delete_alias,
    resolve_alias,
)


def _is_ctrl(event) -> bool:
    return bool(event.mod & pygame.KMOD_CTRL)


def _history_scope() -> str:
    if rt.state.get("mode") == "util_run":
        return f"util:{rt.UTILITIES[rt.state.get('util_sel', 0)][0]}"
    return rt.state.get("tool") or "_global"


def _clean_single_line_paste(text: str) -> str:
    return (text or "").replace("\r\n", " ").replace("\n", " ").replace("\r", " ")


def _handle_meta_command(raw_text: str):
    txt = raw_text.strip()
    if txt == "aliases":
        rt.state["mode"] = "aliases"
        rt.state["alias_mode"] = "list"
        return True, ""
    if txt.startswith("alias ") and "=" in txt:
        k, v = txt[6:].strip().split("=", 1)
        _, msg = set_alias(k, v)
        return True, msg
    if txt.startswith("unalias "):
        _, msg = delete_alias(txt[8:].strip())
        return True, msg
    if txt.startswith("threads "):
        try:
            val = rt.set_threads(txt.split(None, 1)[1])
            return True, f"rt.threads установлено в {val}"
        except ValueError as e:
            return True, f"Ошибка: {e}"
    return False, ""


def draw_aliases(screen, fonts):
    f, big, small = fonts
    clear_buttons()
    screen.fill(rt.BG_COLOR)
    screen.blit(big.render("ALIASES / ПСЕВДОНИМЫ", True, rt.RED_BRIGHT), (24, 20))
    mode = rt.state["alias_mode"]

    if mode in ("add_name", "add_cmd"):
        prompt = "Имя алиаса (без пробелов):" if mode == "add_name" else f"Значение для '{rt.state['alias_tmp_name']}':"
        cur_val = rt.state["alias_tmp_name"] if mode == "add_name" else rt.state["alias_tmp_cmd"]
        screen.blit(f.render(prompt, True, rt.RED_MAIN), (24, 110))
        pygame.draw.rect(screen, rt.RED_BRIGHT, pygame.Rect(24, 140, rt.WIDTH - 48, 32), 2)
        cursor = "|" if pygame.time.get_ticks() // 500 % 2 == 0 else " "
        screen.blit(f.render(cur_val[-85:] + cursor, True, rt.RED_BRIGHT), (30, 145))

        by = 188
        draw_button(screen, small, pygame.Rect(24, by, 140, 30), "[CTRL+V] PASTE", "alias_paste")
        draw_button(screen, small, pygame.Rect(174, by, 140, 30), "[CTRL+C] COPY", "alias_copy_input")
        draw_button(screen, small, pygame.Rect(324, by, 160, 30), "[ENTER] SAVE", "alias_submit", active=True)
        draw_button(screen, small, pygame.Rect(494, by, 140, 30), "[ESC] CANCEL", "alias_cancel")
        if rt.state["alias_msg"]:
            screen.blit(small.render(rt.state["alias_msg"], True, rt.RED_BRIGHT), (24, 232))
        draw_toast(screen, small)
        return

    # Top action buttons
    by = 62
    draw_button(screen, small, pygame.Rect(24, by, 120, 30), "[N] NEW", "alias_new", active=True)
    draw_button(screen, small, pygame.Rect(154, by, 120, 30), "[E] EDIT", "alias_edit")
    draw_button(screen, small, pygame.Rect(284, by, 130, 30), "[D] DELETE", "alias_delete")
    draw_button(screen, small, pygame.Rect(424, by, 140, 30), "[ENTER] COPY", "alias_copy")
    draw_arrow_button(screen, pygame.Rect(574, by, 32, 30), "up", "alias_up")
    draw_arrow_button(screen, pygame.Rect(612, by, 32, 30), "down", "alias_down")
    draw_button(screen, small, pygame.Rect(rt.WIDTH - 164, by, 140, 30), "[ESC] BACK", "back_hud")

    hint_alias = "Алиас = короткое имя для команды/IP/домена (при вводе заменяется автоматически)."
    screen.blit(small.render(hint_alias, True, rt.RED_DIM), (24, 100))
    if rt.state["alias_msg"]:
        screen.blit(small.render(rt.state["alias_msg"], True, rt.RED_BRIGHT), (24, 118))

    items = list(rt.state["aliases"].items())
    if not items:
        screen.blit(f.render("Список алиасов пуст. Нажмите [N] NEW, чтобы создать.", True, rt.RED_MAIN), (24, 148))
        draw_toast(screen, small)
        return

    rt.state["alias_sel"] = max(0, min(len(items) - 1, rt.state["alias_sel"]))
    y = 142
    mpos = pygame.mouse.get_pos()
    for idx, (k, v) in enumerate(items[:14]):
        active = idx == rt.state["alias_sel"]
        row_rect = pygame.Rect(20, y - 2, rt.WIDTH - 40, 30)
        screen.blit(f.render(f"{'> ' if active else '  '}{k:<16} -> {v[:65]}", True, rt.RED_BRIGHT if active else rt.RED_MAIN), (24, y + 2))
        register_click_zone(row_rect, "alias_select", idx)
        y += 34
    draw_toast(screen, small)


def _submit_single_value(raw_val: str, results: list):
    trimmed = (raw_val or "").strip()
    if trimmed:
        add_history(trimmed, scope=_history_scope())
    expanded = resolve_alias(trimmed)
    handled, meta_msg = _handle_meta_command(expanded)
    if handled:
        if meta_msg:
            results.append(f"[+] {meta_msg}")
        rt.state["tool_done"] = True
        return
    if rt.state.get("tool"):
        rt.state.setdefault("last_tool_inputs", {})[rt.state["tool"]] = trimmed
    save_user_prefs()
    pending = rt.state["_pending"]
    rt.state["_pending"] = None

    def worker():
        try:
            dispatch_pending(pending[0], expanded, results)
        except Exception as e:
            results.append(f"# ошибка: {e}")
        rt.state["tool_done"] = True

    t = threading.Thread(target=worker, daemon=True)
    rt.state["running_thread"] = t
    t.start()


def _submit_multi_values(vals: list, results: list):
    joined = " | ".join([v.strip() for v in vals if v.strip()])
    if joined:
        add_history(joined, scope=_history_scope())
    resolved_vals = [resolve_alias(v.strip()) for v in vals]
    if rt.state.get("tool"):
        rt.state.setdefault("last_tool_inputs", {})[rt.state["tool"]] = [v.strip() for v in vals]
    save_user_prefs()
    pending = rt.state["_pending"]
    rt.state["_pending"] = None

    def worker():
        try:
            dispatch_pending(pending[0], tuple(resolved_vals), results)
        except Exception as e:
            results.append(f"# ошибка: {e}")
        rt.state["tool_done"] = True

    t = threading.Thread(target=worker, daemon=True)
    rt.state["running_thread"] = t
    t.start()


def _launch_selected_from_hud():
    if rt.state["panel"] == 2:
        rt.state["mode"] = "utils_menu"
    else:
        cur_list = rt.NETWORK_TOOLS if rt.state["panel"] == 0 else rt.OSINT_TOOLS
        start_tool(cur_list[rt.state["sel"]][0])
        rt.state["mode"] = "tool"


def _dispatch_button_action(action_id, payload):
    """Handle all clickable UI button actions; returns False if app should quit."""
    if action_id == "quit_app":
        return False
    if action_id == "open_settings":
        rt.state["mode"] = "settings"
    elif action_id == "open_aliases":
        rt.state["alias_mode"] = "list"
        rt.state["alias_msg"] = ""
        rt.state["mode"] = "aliases"
    elif action_id == "back_hud":
        rt.state["input_active"] = False
        rt.state["multi_input"] = False
        reset_history_cursor()
        rt.state["mode"] = "hud"
    elif action_id == "back_settings":
        rt.state["mode"] = "settings"
    elif action_id == "back_utils":
        reset_history_cursor()
        rt.state["mode"] = "utils_menu"
    elif action_id == "open_url" and payload:
        webbrowser.open(payload)
        set_toast(f"Открыто: {payload}")
    elif action_id == "panel_up":
        rt.state["panel"] = payload
        rt.state["sel"] = max(0, rt.state["sel"] - 1)
    elif action_id == "panel_down":
        rt.state["panel"] = payload
        cur_list = rt.NETWORK_TOOLS if payload == 0 else rt.OSINT_TOOLS
        rt.state["sel"] = min(len(cur_list) - 1, rt.state["sel"] + 1)
    elif action_id == "select_tool":
        pi, idx = payload
        already = (rt.state["panel"] == pi and rt.state["sel"] == idx)
        rt.state["panel"] = pi
        rt.state["sel"] = idx
        if already:
            _launch_selected_from_hud()
    elif action_id == "switch_panel":
        rt.state["panel"] = 0 if rt.state["panel"] == 2 else 2
        rt.state["sel"] = 0
    elif action_id == "open_utils":
        rt.state["panel"] = 2
        rt.state["mode"] = "utils_menu"
    elif action_id == "run_selected":
        _launch_selected_from_hud()
    elif action_id in ("theme_prev", "theme_next"):
        tn = list(rt.THEMES)
        step = -1 if action_id == "theme_prev" else 1
        rt.state["theme"] = tn[(tn.index(rt.state["theme"]) + step) % len(tn)]
        apply_theme()
        save_user_prefs()
    elif action_id in ("lang_prev", "lang_next"):
        step = -1 if action_id == "lang_prev" else 1
        rt.state["language"] = LANGUAGES[(LANGUAGES.index(rt.state["language"]) + step) % len(LANGUAGES)]
        save_user_prefs()
    elif action_id == "open_credits":
        rt.state["mode"] = "credits"
    elif action_id == "alias_new":
        rt.state["alias_tmp_name"] = ""
        rt.state["alias_tmp_cmd"] = ""
        rt.state["alias_mode"] = "add_name"
    elif action_id == "alias_edit":
        items = list(rt.state["aliases"].items())
        if items:
            k, v = items[rt.state["alias_sel"]]
            rt.state["alias_tmp_name"] = k
            rt.state["alias_tmp_cmd"] = v
            rt.state["alias_mode"] = "add_cmd"
    elif action_id == "alias_delete":
        items = list(rt.state["aliases"].items())
        if items:
            k, _ = items[rt.state["alias_sel"]]
            _, msg = delete_alias(k)
            rt.state["alias_msg"] = msg
    elif action_id == "alias_copy":
        items = list(rt.state["aliases"].items())
        if items:
            k, v = items[rt.state["alias_sel"]]
            if copy_to_clipboard(v):
                rt.state["alias_msg"] = f"Команда для '{k}' скопирована"
                set_toast(f"Скопировано: {v}")
    elif action_id == "alias_up":
        items = list(rt.state["aliases"].items())
        if items:
            rt.state["alias_sel"] = (rt.state["alias_sel"] - 1) % len(items)
    elif action_id == "alias_down":
        items = list(rt.state["aliases"].items())
        if items:
            rt.state["alias_sel"] = (rt.state["alias_sel"] + 1) % len(items)
    elif action_id == "alias_select":
        rt.state["alias_sel"] = payload
    elif action_id == "alias_paste":
        pasted = _clean_single_line_paste(paste_from_clipboard())
        if rt.state["alias_mode"] == "add_name":
            rt.state["alias_tmp_name"] += pasted.strip()
        else:
            rt.state["alias_tmp_cmd"] += pasted
    elif action_id == "alias_copy_input":
        cur = rt.state["alias_tmp_name"] if rt.state["alias_mode"] == "add_name" else rt.state["alias_tmp_cmd"]
        if copy_to_clipboard(cur):
            set_toast("Скопировано в буфер обмена")
    elif action_id == "alias_submit":
        if rt.state["alias_mode"] == "add_name":
            if rt.state["alias_tmp_name"].strip():
                rt.state["alias_mode"] = "add_cmd"
            else:
                rt.state["alias_msg"] = "Имя алиаса не может быть пустым"
        else:
            _, msg = set_alias(rt.state["alias_tmp_name"], rt.state["alias_tmp_cmd"])
            rt.state["alias_msg"] = msg
            rt.state["alias_tmp_name"] = ""
            rt.state["alias_tmp_cmd"] = ""
            rt.state["alias_mode"] = "list"
    elif action_id == "alias_cancel":
        rt.state["alias_mode"] = "list"
        rt.state["alias_tmp_name"] = ""
        rt.state["alias_tmp_cmd"] = ""
    elif action_id == "util_up":
        rt.state["util_sel"] = max(0, rt.state["util_sel"] - 1)
    elif action_id == "util_down":
        rt.state["util_sel"] = min(len(rt.UTILITIES) - 1, rt.state["util_sel"] + 1)
    elif action_id == "util_select":
        already = (rt.state["util_sel"] == payload)
        rt.state["util_sel"] = payload
        if already:
            rt.state["util_input"] = ""
            rt.state["util_output"] = ""
            rt.state["util_ran"] = False
            reset_history_cursor()
            rt.state["mode"] = "util_run"
    elif action_id == "util_open":
        rt.state["util_input"] = ""
        rt.state["util_output"] = ""
        rt.state["util_ran"] = False
        reset_history_cursor()
        rt.state["mode"] = "util_run"
    elif action_id == "util_hist_prev":
        rt.state["util_input"] = navigate_history(-1, rt.state["util_input"], scope=_history_scope())
    elif action_id == "util_hist_next":
        rt.state["util_input"] = navigate_history(1, rt.state["util_input"], scope=_history_scope())
    elif action_id == "util_paste":
        rt.state["util_input"] += _clean_single_line_paste(paste_from_clipboard())
    elif action_id == "util_copy":
        if copy_to_clipboard(rt.state["util_output"] or rt.state["util_input"]):
            set_toast("Скопировано в буфер обмена")
    elif action_id == "util_exec":
        raw_u = rt.state["util_input"]
        if raw_u.strip():
            add_history(raw_u.strip(), scope=_history_scope())
        resolved_u = resolve_alias(raw_u)
        rt.state["util_output"] = run_util(rt.UTILITIES[rt.state["util_sel"]][0], resolved_u)
        rt.state["util_ran"] = True
        save_user_prefs()
    elif action_id == "tool_focus_field":
        reset_history_cursor()
        rt.state["input_field_idx"] = payload
    elif action_id == "tool_next_field":
        if rt.state["input_fields"]:
            reset_history_cursor()
            rt.state["input_field_idx"] = (rt.state["input_field_idx"] + 1) % len(rt.state["input_fields"])
    elif action_id == "tool_hist_prev":
        if rt.state["multi_input"]:
            idx = rt.state["input_field_idx"]
            lbl, cur_v = rt.state["input_fields"][idx]
            rt.state["input_fields"][idx] = (lbl, navigate_history(-1, cur_v, scope=_history_scope()))
        elif rt.state["input_active"]:
            rt.state["input_value"] = navigate_history(-1, rt.state["input_value"], scope=_history_scope())
    elif action_id == "tool_hist_next":
        if rt.state["multi_input"]:
            idx = rt.state["input_field_idx"]
            lbl, cur_v = rt.state["input_fields"][idx]
            rt.state["input_fields"][idx] = (lbl, navigate_history(1, cur_v, scope=_history_scope()))
        elif rt.state["input_active"]:
            rt.state["input_value"] = navigate_history(1, rt.state["input_value"], scope=_history_scope())
    elif action_id == "tool_paste":
        pasted = _clean_single_line_paste(paste_from_clipboard())
        if rt.state["multi_input"]:
            idx = rt.state["input_field_idx"]
            lbl, cur_v = rt.state["input_fields"][idx]
            rt.state["input_fields"][idx] = (lbl, cur_v + pasted)
        elif rt.state["input_active"]:
            rt.state["input_value"] += pasted
    elif action_id == "tool_copy_input":
        if rt.state["multi_input"]:
            idx = rt.state["input_field_idx"]
            _, cur_v = rt.state["input_fields"][idx]
            if copy_to_clipboard(cur_v):
                set_toast("Скопировано в буфер обмена")
        elif rt.state["input_active"]:
            if copy_to_clipboard(rt.state["input_value"]):
                set_toast("Скопировано в буфер обмена")
    elif action_id == "tool_submit_single":
        val = rt.state["input_value"].strip()
        rt.state["input_active"] = False
        rt.state["input_value"] = ""
        reset_history_cursor()
        _submit_single_value(val, rt.state["tool_results"])
    elif action_id == "tool_submit_multi":
        vals = [v for (_, v) in rt.state["input_fields"]]
        rt.state["multi_input"] = False
        reset_history_cursor()
        _submit_multi_values(vals, rt.state["tool_results"])
    elif action_id == "tool_scroll_up":
        rt.state["scroll"] = max(0, rt.state["scroll"] - 3)
    elif action_id == "tool_scroll_down":
        rt.state["scroll"] = min(max(0, len(rt.state["tool_results"]) - 30), rt.state["scroll"] + 3)
    elif action_id == "tool_copy_results":
        if copy_to_clipboard("\n".join(rt.state["tool_results"])):
            set_toast("Результаты скопированы в буфер обмена")
    return True


def run_fsosiety_app():
    pygame.init()
    screen = pygame.display.set_mode((rt.WIDTH, rt.HEIGHT))
    pygame.display.set_caption('fsosiety mod by mr.larper')
    init_clipboard()
    load_history()
    load_aliases()
    load_user_prefs()
    clock = pygame.time.Clock()
    fonts = (
        pygame.font.SysFont('couriernew', 16, bold=True),
        pygame.font.SysFont('couriernew', 22, bold=True),
        pygame.font.SysFont('couriernew', 13),
    )
    boot_intro(screen, clock)
    running = True
    apply_theme()
    while running:
        update_theme_colors()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEWHEEL:
                if rt.state['mode'] == 'hud':
                    mx, _ = pygame.mouse.get_pos()
                    pi = 0 if mx < rt.WIDTH // 2 else 1
                    rt.state['panel'] = pi
                    cur_list = rt.NETWORK_TOOLS if pi == 0 else rt.OSINT_TOOLS
                    rt.state['sel'] = max(0, min(len(cur_list) - 1, rt.state['sel'] - event.y))
                elif rt.state['mode'] == 'tool' and rt.state['tool_done']:
                    rt.state['scroll'] = max(0, min(max(0, len(rt.state['tool_results']) - 30), rt.state['scroll'] - event.y * 2))
                elif rt.state['mode'] == 'utils_menu':
                    rt.state['util_sel'] = max(0, min(len(rt.UTILITIES) - 1, rt.state['util_sel'] - event.y))
                elif rt.state['mode'] == 'aliases' and rt.state['alias_mode'] == 'list':
                    items = list(rt.state['aliases'].items())
                    if items:
                        rt.state['alias_sel'] = (rt.state['alias_sel'] - event.y) % len(items)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # 1) Check clickable URLs in tool results first
                if rt.state['mode'] == 'tool' and rt.state['tool_done']:
                    clicked_url = None
                    for lrect, lurl in rt.state.get('tool_link_rects', []):
                        if lrect.collidepoint(event.pos):
                            clicked_url = lurl
                            break
                    if clicked_url:
                        webbrowser.open(clicked_url)
                        set_toast(f"Открыто: {clicked_url}")
                        continue
                # 2) Check registered UI buttons
                act, payload = handle_button_click(event.pos)
                if act:
                    if not _dispatch_button_action(act, payload):
                        running = False
                    continue
            elif event.type == pygame.KEYDOWN:
                if rt.state['mode'] == 'hud':
                    if event.key == pygame.K_f:
                        rt.state['mode'] = 'settings'
                    elif event.key == pygame.K_a:
                        rt.state['alias_mode'] = 'list'
                        rt.state['alias_msg'] = ''
                        rt.state['mode'] = 'aliases'
                    elif event.key == pygame.K_u:
                        rt.state['panel'] = 2
                        rt.state['mode'] = 'utils_menu'
                    elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                        running = False
                    elif event.key == pygame.K_LEFT:
                        rt.state['panel'] = 0
                        rt.state['sel'] = min(rt.state['sel'], len(rt.NETWORK_TOOLS) - 1)
                    elif event.key == pygame.K_RIGHT:
                        rt.state['panel'] = 1
                        rt.state['sel'] = min(rt.state['sel'], len(rt.OSINT_TOOLS) - 1)
                    elif event.key == pygame.K_TAB:
                        rt.state['panel'] = 2
                        rt.state['mode'] = 'utils_menu'
                    elif event.key == pygame.K_UP and rt.state['panel'] in (0, 1):
                        rt.state['sel'] = max(0, rt.state['sel'] - 1)
                    elif event.key == pygame.K_DOWN and rt.state['panel'] in (0, 1):
                        cur_list = rt.NETWORK_TOOLS if rt.state['panel'] == 0 else rt.OSINT_TOOLS
                        rt.state['sel'] = min(len(cur_list) - 1, rt.state['sel'] + 1)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        _launch_selected_from_hud()
                elif rt.state['mode'] == 'aliases':
                    amode = rt.state['alias_mode']
                    if amode in ('add_name', 'add_cmd'):
                        if event.key == pygame.K_ESCAPE:
                            _dispatch_button_action('alias_cancel', None)
                        elif _is_ctrl(event) and event.key == pygame.K_v:
                            _dispatch_button_action('alias_paste', None)
                        elif _is_ctrl(event) and event.key == pygame.K_c:
                            _dispatch_button_action('alias_copy_input', None)
                        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                            _dispatch_button_action('alias_submit', None)
                        elif event.key == pygame.K_BACKSPACE:
                            if amode == 'add_name':
                                rt.state['alias_tmp_name'] = rt.state['alias_tmp_name'][:-1]
                            else:
                                rt.state['alias_tmp_cmd'] = rt.state['alias_tmp_cmd'][:-1]
                        elif event.unicode and event.unicode.isprintable() and not _is_ctrl(event):
                            if amode == 'add_name':
                                rt.state['alias_tmp_name'] += event.unicode
                            else:
                                rt.state['alias_tmp_cmd'] += event.unicode
                    else:
                        items = list(rt.state['aliases'].items())
                        if event.key in (pygame.K_ESCAPE, pygame.K_q):
                            rt.state['mode'] = 'hud'
                        elif event.key == pygame.K_UP and items:
                            rt.state['alias_sel'] = (rt.state['alias_sel'] - 1) % len(items)
                        elif event.key == pygame.K_DOWN and items:
                            rt.state['alias_sel'] = (rt.state['alias_sel'] + 1) % len(items)
                        elif event.key == pygame.K_n:
                            _dispatch_button_action('alias_new', None)
                        elif event.key == pygame.K_e and items:
                            _dispatch_button_action('alias_edit', None)
                        elif event.key in (pygame.K_d, pygame.K_DELETE) and items:
                            _dispatch_button_action('alias_delete', None)
                        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and items:
                            _dispatch_button_action('alias_copy', None)
                elif rt.state['mode'] == 'settings':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'hud'
                    elif event.key == pygame.K_UP:
                        rt.state['settings_sel'] = (rt.state['settings_sel'] - 1) % 3
                    elif event.key == pygame.K_DOWN:
                        rt.state['settings_sel'] = (rt.state['settings_sel'] + 1) % 3
                    elif event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN, pygame.K_KP_ENTER):
                        if rt.state['settings_sel'] == 0:
                            _dispatch_button_action('theme_prev' if event.key == pygame.K_LEFT else 'theme_next', None)
                        elif rt.state['settings_sel'] == 1:
                            _dispatch_button_action('lang_prev' if event.key == pygame.K_LEFT else 'lang_next', None)
                        else:
                            rt.state['mode'] = 'credits'
                elif rt.state['mode'] == 'credits':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q, pygame.K_RETURN, pygame.K_KP_ENTER):
                        rt.state['mode'] = 'settings'
                elif rt.state['mode'] == 'tool':
                    if rt.state['multi_input']:
                        idx = rt.state['input_field_idx']
                        cur_label, cur_val = rt.state['input_fields'][idx]
                        if event.key == pygame.K_ESCAPE:
                            _dispatch_button_action('back_hud', None)
                        elif _is_ctrl(event) and event.key == pygame.K_v:
                            _dispatch_button_action('tool_paste', None)
                        elif _is_ctrl(event) and event.key == pygame.K_c:
                            _dispatch_button_action('tool_copy_input', None)
                        elif event.key == pygame.K_UP:
                            _dispatch_button_action('tool_hist_prev', None)
                        elif event.key == pygame.K_DOWN:
                            _dispatch_button_action('tool_hist_next', None)
                        elif event.key == pygame.K_TAB:
                            _dispatch_button_action('tool_next_field', None)
                        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                            if idx == len(rt.state['input_fields']) - 1:
                                _dispatch_button_action('tool_submit_multi', None)
                            else:
                                reset_history_cursor()
                                rt.state['input_field_idx'] += 1
                        elif event.key == pygame.K_BACKSPACE:
                            rt.state['input_fields'][idx] = (cur_label, cur_val[:-1])
                        elif event.unicode and event.unicode.isprintable() and not _is_ctrl(event):
                            rt.state['input_fields'][idx] = (cur_label, cur_val + event.unicode)
                    elif rt.state['input_active']:
                        if event.key == pygame.K_ESCAPE:
                            _dispatch_button_action('back_hud', None)
                        elif _is_ctrl(event) and event.key == pygame.K_v:
                            _dispatch_button_action('tool_paste', None)
                        elif _is_ctrl(event) and event.key == pygame.K_c:
                            _dispatch_button_action('tool_copy_input', None)
                        elif event.key == pygame.K_UP:
                            _dispatch_button_action('tool_hist_prev', None)
                        elif event.key == pygame.K_DOWN:
                            _dispatch_button_action('tool_hist_next', None)
                        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                            _dispatch_button_action('tool_submit_single', None)
                        elif event.key == pygame.K_BACKSPACE:
                            rt.state['input_value'] = rt.state['input_value'][:-1]
                        elif event.unicode and event.unicode.isprintable() and not _is_ctrl(event):
                            rt.state['input_value'] += event.unicode
                    else:
                        if _is_ctrl(event) and event.key == pygame.K_c:
                            _dispatch_button_action('tool_copy_results', None)
                        elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                            rt.state['mode'] = 'hud'
                        elif event.key == pygame.K_UP:
                            rt.state['scroll'] = max(0, rt.state['scroll'] - 1)
                        elif event.key == pygame.K_DOWN:
                            rt.state['scroll'] = min(max(0, len(rt.state['tool_results']) - 30), rt.state['scroll'] + 1)
                elif rt.state['mode'] == 'utils_menu':
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        rt.state['mode'] = 'hud'
                    elif event.key == pygame.K_UP:
                        _dispatch_button_action('util_up', None)
                    elif event.key == pygame.K_DOWN:
                        _dispatch_button_action('util_down', None)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        _dispatch_button_action('util_open', None)
                elif rt.state['mode'] == 'util_run':
                    if event.key == pygame.K_ESCAPE:
                        _dispatch_button_action('back_utils', None)
                    elif _is_ctrl(event) and event.key == pygame.K_v:
                        _dispatch_button_action('util_paste', None)
                    elif _is_ctrl(event) and event.key == pygame.K_c:
                        _dispatch_button_action('util_copy', None)
                    elif event.key == pygame.K_UP:
                        _dispatch_button_action('util_hist_prev', None)
                    elif event.key == pygame.K_DOWN:
                        _dispatch_button_action('util_hist_next', None)
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        _dispatch_button_action('util_exec', None)
                    elif event.key == pygame.K_BACKSPACE:
                        rt.state['util_input'] = rt.state['util_input'][:-1]
                    elif event.unicode and event.unicode.isprintable() and not _is_ctrl(event):
                        rt.state['util_input'] += event.unicode
        if rt.state['mode'] == 'tool' and (not rt.state['input_active']) and (not rt.state['multi_input']):
            if rt.state['running_thread'] and (not rt.state['running_thread'].is_alive()) and (not rt.state['tool_done']) and (rt.state['_pending'] is None):
                rt.state['tool_done'] = True
        if rt.state['mode'] == 'hud':
            draw_hud(screen, fonts)
        elif rt.state['mode'] == 'aliases':
            draw_aliases(screen, fonts)
        elif rt.state['mode'] == 'settings':
            draw_settings(screen, fonts)
        elif rt.state['mode'] == 'credits':
            draw_credits(screen, fonts)
        elif rt.state['mode'] == 'tool':
            draw_tool(screen, fonts, rt.state['tool'])
        elif rt.state['mode'] == 'utils_menu':
            draw_utils_menu(screen, fonts)
        elif rt.state['mode'] == 'util_run':
            draw_util_run(screen, fonts)
        pygame.display.flip()
        clock.tick(rt.FPS)
    save_user_prefs()
    pygame.quit()
