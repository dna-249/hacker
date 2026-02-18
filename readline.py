import os
import sys


cmd = os.getcwd()
d = os.listdir(cmd)
ds =[]
for i in d:
    if i.startswith('Wi') and i.endswith('xml'):
        ds.append(i)
for f in ds:
    with open(f,'r') as f:
        for lines in f.readlines():
            if 'key' in lines:
                print(lines)