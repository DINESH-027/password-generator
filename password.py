import random

lower="abcdefghijklmnopqrstuvwxyz"
upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
num="0123456789"
specials="!@#$%^&*()_+{}[]<>/?,."

all=""
if lower:
    all+=lower
if upper:
    all+=upper
if num:
    all+=num
if specials:
    all+=specials
    
len=10

password="".join(random.sample(all,len))
print(password)
