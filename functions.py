letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Would you like to encode or decode the message?\n").lower()
text = input("Enter the message or text\n").lower()
shift = int(input("How many shifts would you like to use?\n"))

def message(original,shifted,choice):
    final = ""
    if choice == "decode":
        shifted *= -1
    for x in original:
        res = letters.index(x) + shifted
        res %= len(letters)
        final += letters[res]
    print(f"MESSAGE = {final}")

message(text, shift, direction)