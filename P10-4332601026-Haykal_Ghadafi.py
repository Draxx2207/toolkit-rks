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

