#JENIS-JENIS EKSPRESI
"""
Pada dasarnya, jenis-jenis ekspresi dibagi menjadi dua, yaitu:
1. Menurut jumlah operan (arity) dari operator
2. Menurut tipe data yang dihasilkan
"""

#EKSPRESI MENURUT ARTY DARI OPERATOR
#1. Ekspresi biner merupakan jenis yang memiliki dua operan. Contohnya penjumlahan, penguranagan, perkalian, pembagian, perapangkatan, lebih kecil dari, lebih kecil dari sama dengan, lebih besar dari, lebih besar dari sama dengan, modulus, sama dengan, dan tidak sama dengan.
biner1 = 1
biner2 = 3
biner3 = biner1 + biner2
print(biner3)
print('Contoh ekspresi biner:', biner1 + biner2)

#2. Ekspresi uner adalah jenis ekspresi yang memiliki bentuk dasar operasi dengan satu operan. Contohnya increment (x+=1), decrement (x-=1), dan negasi (not x).
a = True
a = not a
print(a)
b = 6
b -= 1
print(b)

#EKSPRESI MENURUT TIPE DATA YANG DIHASILKAN
#1. Ekspresi aritmatika: Ekspresi yang memiliki operan bertipe numberik dan menghasilkan numerik
print('Ekspresi Aritmatika:', 2+2)
#2. Ekspresi relasional: Ekspresi yang memiliki operan bertipe numberik dan menghasilkan nilai boolean/logika
print('Ekspresi Relasional', 3<10)
#3. Ekspresi logika: Ekspresi yang memiliki operan bertipa boolean/logika dan menghasilkan nilai boolean/logika
print('Ekspresi Logika', True or False)