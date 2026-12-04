# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 21:38:50 2026

@author: marco
"""

#%% Intro

file = "Day4.txt"
with open(file, "r") as f:
    data = f.read().splitlines()

#%% Function

def FindInstructionLen(d):
    for n in range(1,len(d)+1):
        sent = True
        temp = [(d[i:i+n]) for i in range(0, len(d), n)]
        temp[-1] = temp[-1] + (n-len(temp[-1]))*"?"
        for k in range(n):
            if len(set([t[k] for t in temp if t[k] != "?"])) > 1:
                sent = False
        if sent:
            return n
    
#%% Part 1

sol1 = 0
for d in data:
    sol1 += FindInstructionLen(d)

#%% Part 2

sol2 = FindInstructionLen("".join(data))


