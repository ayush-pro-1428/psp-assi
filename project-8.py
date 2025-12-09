def shift(string, number):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    ans = ''
    


    for i in string:
        if i in alphabet:

            inde = alphabet.find(i)

            toShift = inde + number

            while toShift > 26:
                toShift = toShift-26




            ans += alphabet[toShift-1]

    return ans
            

a = input("Enter Word: ")
for i in range(1, 26):
    print(f"Key {i}:{shift(a,i)}  ")

            
