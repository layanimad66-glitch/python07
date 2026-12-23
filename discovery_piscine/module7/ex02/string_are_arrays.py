#!/usr/bin/env python3

import sys

if len(sys.argv) == 2:
    word = sys.argv[1]
    result = ""

    for letter in word:
        if letter == "z":
            result = result + "z"

    if result == "":
        print("none")
    else:
        print(result)
else:
    print("none")
