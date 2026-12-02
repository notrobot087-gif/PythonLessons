def stars(s):
    if len(s)==1:
        return s
    return s[0]+"*"+stars(s[1:])
print(stars("hello"))
