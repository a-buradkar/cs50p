import helper as h
from math import sqrt

def factors(num):
    return [i 
     for i in range(1, num+1) 
     if num % i == 0]

def transpose(txt, key):
    sze = len(key)
    for i in range(len(txt)//sze):
        print("".join(txt[sze*i:sze*(i+1)][key[j]] for j in range(sze)))

KEY="abcdefgh"
TEXT=h.clean(h.fread("data.txt"))
print(h.num_key(KEY))
print(transpose(TEXT, h.num_key(KEY))) # what the hell is going on here when runnning on data.txt...