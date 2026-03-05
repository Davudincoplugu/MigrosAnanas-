import random
import time
A = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
time.sleep(1)
B = int(input(" parolun uzunlugunu girin ( 10 sozcuk ustu olursa 1 dane gofret borclusunuz)"))

parola = ""

for i in range(A):
    parola += random.choice(A)

print(parola)