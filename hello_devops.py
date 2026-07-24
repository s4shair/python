# hello_devops.py
#!/usr/bin/env python3
"""First Python script with version control"""

import platform
import os

def get_system_info():
    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "user": os.getenv("USER")
    }

if __name__ == "__main__":
    info = get_system_info()
    print(f"Hello DevOps! I'm {info['user']} on {info['hostname']}")

