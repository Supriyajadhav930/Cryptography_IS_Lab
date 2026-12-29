

text = input("Enter plain text: ").upper()
shift = int(input("Enter shift value: "))

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


cipher = ""

for ch in text:
    if ch in letters:
        pos = letters.index(ch)
        new_pos = (pos + shift) % 26
        cipher += letters[new_pos]
    else:
        cipher += ch

print("Cipher Text:", cipher)

plain = ""

for ch in cipher:
    if ch in letters:
        pos = letters.index(ch)
        new_pos = (pos - shift) % 26
        plain += letters[new_pos]
    else:
        plain += ch

print("Plain Text:", plain)

       
       
