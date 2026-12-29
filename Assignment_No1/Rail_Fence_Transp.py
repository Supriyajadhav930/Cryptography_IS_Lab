plain_text= "SUPRIYA"
key = 2

rail1 = ""
rail2 = ""

for i in range(len(plain_text)):
    if i%2==0:
        rail1 += plain_text[i]
    else:
        rail2 += plain_text[i]  

cipher = rail1 + rail2
print("Plain Text :", plain_text)
print("Key :",key)
print("Cipher:", cipher)         

