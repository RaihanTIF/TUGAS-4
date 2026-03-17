Angka1 = input("masukkan angka pertama: ")
Angka2 = input("masukkan angka kedua: ")    
try:
    Angka1 = int(Angka1)
    Angka2 = int(Angka2)
    hasil = Angka1 + Angka2 
    print("hasil penjumlahan: ", hasil)
except ValueError:
    print("Inputan tidak valid. Pastikan inputan anda dalam bentuk angka.") 
