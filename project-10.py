import random
import string
guessPass = input()

guessPassLi = []
for i in guessPass:
    guessPassLi.append(i)

length = len(guessPass)
tr = [" "]*length
print(len(tr))

def randomChar():
    return random.choice(string.ascii_letters)

cnt = 0
print("hi")

while True:
    print(cnt, tr)

    for i in range(length):

        while guessPassLi[i] != tr[i]:
            tr[i] = randomChar()
            print(cnt,tr[i], tr)
            cnt += 1

    if tr == guessPassLi:
        print(cnt, tr)
        break

            


    


    
