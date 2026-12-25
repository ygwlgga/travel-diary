import os
import subprocess
import sys

manage = [sys.executable, "manage.py"]
subprocess.run([*manage, "migrate", "--noinput"], check=True)
os.execv(sys.executable, [*manage, "runserver", "0.0.0.0:8000", "--noreload"])
