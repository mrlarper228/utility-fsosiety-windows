# fsosiety mod by mr.larper (Windows Edition)

Многофункциональная утилита на Python (`fsosiety_mod_by_mr_larper.py`) с сетевыми, OSINT-инструментами и встроенными утилитами.

## Пошаговая установка и запуск (Windows)

1. Установи **Python 3.13, 3.14 или 3.15 (64-bit)** с официального сайта `python.org` (при установке обязательно поставь галочку **Add Python to PATH**).
2. Распакуй архив в любую папку (желательно без русских символов в пути, например `C:\fsosiety_mod`).
3. Открой папку и настрой ключи:
   * Открой `api_keys.json` (или скопируй `api_keys.example.json` в `api_keys.json`) и впиши ключи для `virustotal`, `abstract`, `abuseipdb`, `urlscan`, `numverify`.
4. Запусти **`start.bat`** двойным кликом:
   * Скрипт сам создаст `.venv`, обновит `pip` и установит `pygame-ce`, `dnspython`, `requests`.
   * После установки сразу откроется окно утилиты.
5. *(По желанию)* Чтобы собрать `.exe` файл, после успешного запуска `start.bat` запусти **`build_exe.bat`** — готовый `.exe` появится в этой же папке.

---

## Управление в программе:

   - [F] — меню настроек (выбор темы RAINBOW / RED / BLUE / GREEN / YELLOW, языка, авторы)
   - [TAB] — переключение между панелями NETWORK, OSINT и UTILITIES
   - [СТРЕЛКИ] / [ENTER] / [ESC] — навигация, запуск и возврат
