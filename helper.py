alp = "abcdefghijklmnopqrstuvwxyz"

def clean(txt) -> str:
    return "".join([c.lower() 
    for c in txt 
    if c.isalpha()])

def refmt(new, src) -> str: # change this one up
    msg = ""
    i=0
    for c in new:
        while not src[i].isalpha():
            msg += src[i]
            i+=1

        if src[i].isupper():
            msg += c.upper()
        else:
            msg += c.lower()
        i+=1

    return msg
     
def num_key(key):
    return [ord(c) - ord('a') for c in key]

def fread(path):
    with open(path) as file:
        return file.read()

def fwrite(path, txt):
    with open(path, "w") as file:
        file.write(txt)

# punctuation detector?
# output preview?