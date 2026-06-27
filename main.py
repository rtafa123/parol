import random
par = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
dlin = int (input("Длина пароля"))
save = ""
for i in range(dlin):
    save += random.choice(par)
print(save)