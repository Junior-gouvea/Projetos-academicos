
def conversorDec_Bin(com):
    num = []
    while True: 
        loc = -1
        resto = int 
        resto = com % 2 
        num.append(resto) 
        com //= 2  
        if com == 1 or com == 0: 
            num.append(1)
            for c in num: 
                print(f"{num[loc]}", end='')
                loc -= 1 
            break 

def conversorDec_Base5(com):
    num = []
    while True:
        loc = -1
        resto = com % 5
        num.append(resto)
        com //= 5
        if com <= 5:
            num.append(com)
            for c in num:
                print(f"{num[loc]}", end='')
                loc -= 1
            break

def conversorDec_Base8(com):
    num = []
    while True:
        loc = -1
        resto = com % 8
        num.append(resto)
        com //= 8
        if com <= 8:
            num.append(com)
            for c in num:
                print(f"{num[loc]}", end='')
                loc -= 1
            break

def conversorDec_Hex(com):
    hexs = "0123456789ABCDEF"
    num = []

    if com == 0:
        print("0")
        return

    while com > 0:
        resto = com % 16
        num.append(hexs[resto])
        com //= 16

    num.reverse()
    for c in num:
        print(c, end="")
    print()  


def conversorBin_Dec(com):
    texto = str(com)
    dec = 0
    ele = 0
    for n in texto[::-1]:
        dec = dec + (2 ** ele) * int(n)
        ele += 1
    return dec

def conversorBase5_Dec(com):
    texto = str(com)
    dec = 0
    ele = 0
    for n in texto[::-1]:
        dec = dec + (5 ** ele) * int(n)
        ele += 1
    return dec

def conversorBase8_Dec(com):
    texto = str(com)
    dec = 0
    ele = 0
    for n in texto[::-1]:
        dec = dec + (8 ** ele) * int(n)
        ele += 1
    return dec

def conversorHex_Dec(com):
    dec = 0
    ele = 0
    for n in com[::-1]:
        if n.upper() == "A":
            n = 10
        elif n.upper() == "B":
            n = 11
        elif n.upper() == "C":
            n = 12
        elif n.upper() == "D":
            n = 13
        elif n.upper() == "E":
            n = 14
        elif n.upper() == "F":
            n = 15
        else:
            n = int(n)  

        dec = dec + (16 ** ele) * n
        ele += 1
    return dec



base1 = int(input("Escolha uma Base para Usar \n(1) - Decimal \n(2) - Binario \n(3) - Base 5 \n(4) - Octal \n(5) - Hexadecimal \n"))

while base1 <= 0 or base1 > 5:
    base1 = int(input("Base Invalida, Tente Novamente \n(1) - Decimal \n(2) - Binario \n(3) - Base 5 \n(4) - Octal \n(5) - Hexadecimal \n"))

if base1 == 5:
    valor = str(input("Digite o Valor: "))
else:
    valor = int(input("Digite o Valor: "))
    
base2 = int(input("Escolha uma Base para Transformar \n(1) - Decimal \n(2) - Binario \n(3) - Base 5 \n(4) - Octal \n(5) - Hexadecimal \n"))

while base2 <= 0 or base2 > 5 or base1 == base2:
    base2 = int(input("Base Invalida, Tente Novamente \n(1) - Decimal \n(2) - Binario \n(3) - Base 5 \n(4) - Octal \n(5) - Hexadecimal \n"))

if (base1 == 1 and base2 == 2):
    conversorDec_Bin(valor)

elif (base1 == 1 and base2 == 3):
    conversorDec_Base5(valor)

elif (base1 == 1 and base2 == 4):
    conversorDec_Base8(valor)

elif (base1 == 1 and base2 == 5):
    conversorDec_Hex(valor)

elif (base1 == 2 and base2 == 1):
    print(conversorBin_Dec(valor))

elif (base1 == 2 and base2 == 3):
    conversorDec_Base5(conversorBin_Dec(valor))

elif (base1 == 2 and base2 == 4):
    conversorDec_Base8(conversorBin_Dec(valor))

elif (base1 == 2 and base2 == 5):
    conversorDec_Hex(conversorBin_Dec(valor))

elif (base1 == 3 and base2 == 1):
    print(conversorBase5_Dec(valor))

elif (base1 == 3 and base2 == 2):
    conversorDec_Bin(conversorBase5_Dec(valor))

elif (base1 == 3 and base2 == 4):
    conversorDec_Base8(conversorBase5_Dec(valor))

elif (base1 == 3 and base2 == 5):
    conversorDec_Hex(conversorBase5_Dec(valor))

elif (base1 == 4 and base2 == 1):
    print(conversorBase8_Dec(valor))

elif (base1 == 4 and base2 == 2):
    conversorDec_Bin(conversorBase8_Dec(valor))

elif (base1 == 4 and base2 == 3):
    conversorDec_Base5(conversorBase8_Dec(valor))

elif (base1 == 4 and base2 == 5):
    conversorDec_Hex(conversorBase8_Dec(valor))

elif (base1 == 5 and base2 == 1):
    print(conversorHex_Dec(valor))

elif (base1 == 5 and base2 == 2):
    conversorDec_Bin(conversorHex_Dec(valor))

elif (base1 == 5 and base2 == 3):
    conversorDec_Base5(conversorHex_Dec(valor))

elif (base1 == 5 and base2 == 4):
    conversorDec_Base8(conversorHex_Dec(valor))

#valor  = int(input("Digite um valor: ")) 

#hex = str(input("Digite o Valor: "))

# conversorDec_Bin(valor)

# conversorDec_Base5(valor)

#conversorDec_Base8(valor)

#conversorDec_Hex(valor)
            
#conversorBin_Dec(valor)

#conversorBase5_Dec(valor)

#conversorBase8_Dec(valor)

#print(conversorBin_Dec(hex))
