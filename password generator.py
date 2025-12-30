import random
print("Password Generetor !")
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
num = ['1','2','3','4','5','6','7','8','9','0']
symbols = ['!','@','#','%','^','&','*','(',')']
nletters = int(input("How many letters you want in your Password?\n"))
nnum = int(input("How many numbers you want in your Password?\n"))
nsymbols = int(input("How many symbols you want in your Password?\n"))
password = []
for char in range(1, nletters + 1):
    password.append(random.choice(letters))
for char in range(1, nnum + 1):
    password.append(random.choice(num))
for char in range(1, nsymbols + 1):
    password.append(random.choice(symbols))
random.shuffle(password)
PASSWORD = ""
for char in password:
    PASSWORD += char
print(PASSWORD)