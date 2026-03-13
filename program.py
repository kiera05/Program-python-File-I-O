# Soal Nomor 1
with open("data.txt", "w") as file:
    file.write("Alma\nAndini\nArini\nDylah\nHanda\nRirin\nUchi")


def hitung_baris(nama_file):
    with open(nama_file, "r") as file:
        jumlah = 0
        for baris in file:
            jumlah += 1
    return jumlah

print("Jumlah baris:", hitung_baris("data.txt"))


# Soal Nomor 2
def tulis_nama():
    nama = ["Alma", "Andini", "Arini", "Dylah", "Handa", "Ririn", "Uchi"]
    
    with open("nama.txt", "w") as file:
        file.write(",".join(nama))

tulis_nama()

with open("nama.txt", "r") as file:
    print(file.read())


# Soal Nomor 3
def tambah_catatan():
    catatan = input("Masukkan catatan baru: ")
    
    with open("catatan.txt", "a") as file:
        file.write(catatan + "\n")

def tampilkan_catatan():
    with open("catatan.txt", "r") as file:
        print("Isi catatan:")
        print(file.read())

tambah_catatan()
tampilkan_catatan()


# Soal Nomor 4
def cari_data(nama):
    with open("data.txt", "r") as file:
        ditemukan = False
        
        for baris in file:
            if nama.lower() in baris.lower():
                print("Data ditemukan:", baris.strip())
                ditemukan = True
        
        if not ditemukan:
            print("Data tidak ditemukan")

nama_dicari = input("Masukkan nama yang ingin dicari: ")
cari_data(nama_dicari)
 