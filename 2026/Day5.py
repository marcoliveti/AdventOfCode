# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 10:30:39 2026

@author: marco
"""

#%% Intro

from itertools import product 
import numpy as np

file = "Day5.txt"
with open(file, "r") as f:
    data = f.read().split(" ")
    
#%% Functions

def Instruction(n,c):
    if "*" in c:
        n *= int(c[2:-1])
    elif "/" in c:
        n = int(np.floor(n/int(c[2:-1])))
    elif "->" in c:
        n = int(str(n).replace(c[1],c[-2]))
    elif "oct" in c:
        n = int(oct(n)[2:])
    elif "bksp" in c:
        if len(str(n)) == 1:
            n = 0
        else:
            n = int(str(n)[:-1])
    else:
        n = int(n*10 + int(c[1]))
    return n

def FindNumber(comb):
    n = 0
    for c in comb:
        n = Instruction(n, c)
    return n
            
#%% Part 1

ints = [d for d in data if len(d) == 3 or "0->" in d]
cmd = [(k,) for k in ints]
for k in ints:
    cmd += [(k, d) for d in data]
    cmd += [(k,) + prod for prod in product(data, data)]
       
nums = []
for c in cmd:
    nums.append(FindNumber(c))
sol1 = sum(set(nums))

#%% Part 2

allNums = [False for i in range(10000)]
start = 0
toCheck = []
sent = True
while sent:
    for d in data:
        newn = Instruction(start, d)
        if newn > 9999:
            continue
        elif allNums[newn] == False:
            allNums[newn] = True
            toCheck.append(newn)
    if len(toCheck) == 0:
        sent = False
    else:
        start = toCheck.pop()

sol2 = sum([i for i in range(len(allNums)) if allNums[i]])
