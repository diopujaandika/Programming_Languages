#JENIS-JENIS OPERATOR
"""
Operator dalam python dikelompokkan menjadi:
1. Operator Aritmatika
2. Operator Relational
3. Operator Logika
4. Operator Assignment
"""

#1. Operator Aritmatika: Operator Matematika
x = 11
y = 5
print(x + y)    #Penjumlahan
print(x - y)    #Pengurangan
print(x * y)    #Perkalian
print(x // y)   #Pembagian Bulat
print(x / y)    #Pembagian Riil
print(x % y)    #Modulo
print(x ** y)   #Pangkat

#2. Opeartor Realtional: Operator perbandingan
print( x == y)  #Sama dengan
print(x != y)   #Tidak sama dengan
print(x > y)    #Lebih besar dari
print(x < y)    #Lebih kecil dari
print(x >= y)   #Lebih besar dari sama dengan
print(x <= y)   #Lebih kecil dari sama dengan

#3. Operator Logika: Operator logika (AND, OR, NOT)
#3.1 Operator AND: Semua operand harus bernilai True
print(True and True)
print(True and False)
print(False and True)
print(False and False)
#3.2 Operator OR: Salah satu operand harus True
print(True or True)
print(True or False)
print(False or True)
print(False or False)
#3.3 Operator NOT: Akan membalik nilai True/False
print(not True)
print(not False)

#4. Opeartor Assignment
#4.1 += : Menyederhanakan operasi x = x + y
x = 11
x += 5
print(x)
#4.2 -= : Menyederhanakan operasi x = x - y
x = 11
x -= 5
print(x)
#4.3 *= : Menyederhanakan operasi x = x * y
x = 11
x *= 5
print(x)
#4.4 /= : Menyederhanakan operasi x = x / y
x = 11
x /= 5
print(x)
#4.5 %= : Menyederhanakan operasi x = x % y
x = 11
x %= 5
print(x)