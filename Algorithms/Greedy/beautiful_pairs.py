#!/bin/python3

import math
import os
import random
import re
import sys
from collections import Counter

#
# Complete the 'beautifulPairs' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY A
#  2. INTEGER_ARRAY B
#

def beautifulPairs(A, B):
    countA = Counter(A)
    countB = Counter(B)
    
    pairs = 0
    for value, c in countA.items():
        pairs += min(c, countB.get(value, 0))
    
    if pairs < len(A):
        return pairs + 1
    else:
        return pairs - 1


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    A = list(map(int, input().rstrip().split()))

    B = list(map(int, input().rstrip().split()))

    result = beautifulPairs(A, B)

    fptr.write(str(result) + '\n')

    fptr.close()
