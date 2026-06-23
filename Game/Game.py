import random 
com = random.randint(1, 100)
tires = 0

while True:
    tires = tires + 1
    hum = int(input("guess your number between 1 - 100 :==> "))

    if hum == com:
        print(f"congratulations you have won {tires} tries!")
        break
    elif hum > com:
        print("sorry worng guess go lower")

    elif hum < com:
        print("sorry wrong guess go higer")

    elif hum < com:
        print("sorry wrong guess go higer ")

        














