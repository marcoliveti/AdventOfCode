# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 08:21:55 2026

@author: marco
"""

#%% Intro

file = 'Day2.txt'

with open(file, "r") as f:
    data = f.read().splitlines()[0]

#%% Part 1

def CalcDist(prg):
    dist = [(path*2)[path.index(prg[i-1])+1:].index(prg[i]) + 1 for i in range(1, len(prg))]
    return sum(dist)

path = "roygbv"
sol1 = CalcDist("r" + data)

#%% Part 2

newPrg = "".join([x*data.count(x) for x in path[0] + path[:0:-1]])
sol2 = CalcDist("r" + newPrg)
