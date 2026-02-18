import string
import getpass
import hashlib
import random

def password_gen(): 
   arr = []
   dic = {}
   for i in range(1000):
       s = string.ascii_letters + string.hexdigits + string.octdigits + string.punctuation
       p =''.join(random.choice(s) for i in range(10))
       dic[i] = p
       items = dic.items()
       arr.append(items)
   print(arr)
password_gen()