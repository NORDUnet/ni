#!/usr/bin/env python
import os
import sys
from pathlib import Path

import dotenv

if __name__ == "__main__":
    dotenv.read_dotenv(os.environ.get('CONFIG_FILE', str(Path(__file__).resolve().parent / '.env')))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "norduni.niweb.settings.prod")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
