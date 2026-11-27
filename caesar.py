import helper as h
import analysis as a

def caesar(txt, key) -> str:
    # todo check key format - must be builtinto this caesar function - accept both chr and int input as the key
    return a.shift(txt, key)


data = "Intro: B (Keyword Substitution Cipher, Key: Prism)"
print(h.clean(data))
print(h.refmt(caesar(h.clean(data), 1), data))