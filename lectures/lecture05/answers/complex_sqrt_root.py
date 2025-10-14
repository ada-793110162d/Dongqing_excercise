#!/usr/bin/env python3

import math

def complex_sqrt(x):
    if x > 0:
        root = math.sqrt(x)
        return (root, -root)
    elif x < 0: 
        root = math.sqrt(-x)
        return (1j * root, -1j * root)
    else:
        return (0, 0)

print(f"The square roots of 4 are: {complex_sqrt(4)}")
