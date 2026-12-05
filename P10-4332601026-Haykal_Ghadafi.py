# Nama  : Haykal Ghadafi
# NIM   : 4332601026
# Kelas : RKS 1A Pagi

import hashlib
import os.path

PORT_BAHAYA = [21, 23, 3389]


#Menu CLI
def main():
    ports = muat_ports("ports.txt")

    while True:
        print("\n== TOOLKIT RKS ==")
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("Pilih [1/2/3/0]: ").strip()

        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash()
        elif pilih == "3":  
            menu_cek_integritas()
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan", pilih, "tidak dikenal.")

if __name__ == "__main__":
    main()


# Soal 1
def hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def menu_cek_integritas():
    nama_berkas = input("Nama berkas: ").strip()
    if not os.path.exists(nama_berkas):
        print(f"Berkas {nama_berkas} tidak ditemukan.")
        return

    hash_sekarang = hash_berkas(nama_berkas)
    nama_baseline = "baseline-" + nama_berkas

    # untuk membandingkan baseline 
    if not os.path.exists(nama_baseline):
        with open(nama_baseline, "w") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {nama_baseline}")
    else:
        with open(nama_baseline, "r") as f:
            hash_tersimpan = f.read().strip()

        if hash_sekarang == hash_tersimpan:
            print(f"AMAN: {nama_berkas} tidak berubah.")
        else:
            print(f"PERINGATAN: {nama_berkas} telah berubah!")

