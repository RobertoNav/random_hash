import hashlib
import random

for i in range(1002):
    r = random.random()
    h = hashlib.md5(str(r).encode()).hexdigest()
    if h[:2] == "00":
        print("FOUND:", h)
        break
    elif i != 1001:
        print("Intento: ", i)
    elif i == 1001:
        print("Se acabaron los intentos")