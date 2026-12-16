import json
import sys

from core import get_status

if len(sys.argv) != 2:
    sys.exit("usage: python cli.py host[:port]")
print(json.dumps(get_status(sys.argv[1]), indent=2))
