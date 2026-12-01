# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 08:40:53 2026

@author: Marco Oliveti
"""

#%% Intro

import numpy as np

file = 'Day1.txt'
    
#%% Part 1

with open(file,"r") as f:
    data = np.array([ int(d) for d in f.read().splitlines()])
    
elem, occ = np.unique(data, return_counts = True)
sol1 = np.prod([elem[k] for k in np.argsort(occ)[-3:]])

#%% Part 2

sol2 = np.prod([elem[k] for k in np.argsort(occ)[:3]])
