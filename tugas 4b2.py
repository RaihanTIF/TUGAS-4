from pathlib import Path

path = Path("guest_book.txt")
angka_list = []

while True:
    login = input("Masukkan angka (jika ingin keluar ketik exit atau 0): ")

    if login.lower() == "exit" or login == "0":
        for angka in angka_list:
            print("angka anda adalah :" + str(angka))
        break
    try:
        angka = int(login)
        angka_list.append(angka)
        path.write_text("\n".join(str(angka) for angka in angka_list))
    except ValueError:
        print("Input tidak valid. Hanya angka yang diperbolehkan. Program akan melanjutkan, silakan masukkan angka lagi.")