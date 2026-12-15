def gen():
    d = 0
    for i in range(5):
        yield d
        d += 1

x = gen()