def ch(c):
    z=c
    for n in range(1000):
        if abs(z)>2: return " .:-=+*%@"[min(n,8)]
        z=z*z+c
    return '#'
print("\n".join("".join(ch(complex(x/20,y/10)) for x in range(-44,17)) for y in range(-12,13)))
