def shift(txt, key) -> str:
    return "".join([chr((ord(c) - ord('a') + key) % 26 + ord('a')) if c.isalpha() 
    else c 
    for c in txt ])
