from pathlib import Path

path = Path("guest_book.txt")
nama_list = []

while True: 
    login = input("Masukkan pengguna (jika ingin keluar ketik exit): ")
    
    if login.lower() == 'exit':  
        for nama in nama_list:
            print("nama pengguna :" + nama)
        break
    
    nama_list.append(login)
    path.write_text("\n".join(nama_list))


