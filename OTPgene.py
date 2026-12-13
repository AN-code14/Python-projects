import random
pin = ""

for i in range(4):
    pin += str(random.randint(0, 9))

print(pin)