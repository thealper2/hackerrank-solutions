#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'maximumPerimeterTriangle' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY sticks as parameter.
#

def is_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a

def maximumPerimeterTriangle(sticks):
    sticks = sorted(sticks)
    n = len(sticks)
    
    for i in range(n - 1, 1, -1):
        c = sticks[i]
        b = sticks[i - 1]
        a = sticks[i - 2]
        if is_triangle(a, b, c):
            return [a, b, c]
    
    return [-1]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    sticks = list(map(int, input().rstrip().split()))

    result = maximumPerimeterTriangle(sticks)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
