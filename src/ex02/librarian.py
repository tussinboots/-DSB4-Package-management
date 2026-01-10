#!/usr/bin/env python3

import sys
import subprocess

if 'lisettto' not in sys.executable:
    raise Exception("wrong env")

result = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True)
print(result.stdout)

with open('requirements.txt', 'w') as f:
    f.write(result.stdout)