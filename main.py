# -*- coding: utf-8 -*-
"""
Main entrypoint for fsosiety mod by mr.larper (modular per-function structure)
"""
import sys
import runtime as rt
from functions.main import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
