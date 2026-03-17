from pathlib import Path

path =Path('guest.txt')
login = input("Masukkan nama anda :")
path.write_text(login)
content = path.read_text()

print("Nama anda adalah :", content)



