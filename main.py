# -*- coding: utf-8 -*-
import os
import sys

APP_ROOT = os.path.dirname(os.path.abspath(__file__))
if APP_ROOT not in sys.path:
    sys.path.insert(0, APP_ROOT)

import runtime as rt
from functions.app_core import run_fsosiety_app

if __name__ == "__main__":
    try:
        run_fsosiety_app()
    except KeyboardInterrupt:
        sys.exit(0)
