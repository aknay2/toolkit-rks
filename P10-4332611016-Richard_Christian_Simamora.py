# Nama  : Richard Christian Simamora
# NIM   : 4332611016
# Kelas : A Reguler Malam (Rekayasa Keamanan Siber)

import hashlib


def hash_berkas(nama):
    h = hashlib.sha256()
    with open(nama, "rb") as f:
        for blok in iter(lambda: f.read(4096), b""):
            h.update(blok)
    return h.hexdigest()


# Soal 3: tangani berkas yang tidak ada saat memuat data
def muat_port(nama="ports.txt"):
    try:
        with open(nama) as f:
            return [baris.strip() for baris in f if baris.strip()]
    except FileNotFoundError:
        print(f"{nama} tidak ada, mulai dengan data kosong.")
        return []


# Soal 1: cek integritas berkas dengan hash
def cek_integritas():
    nama = input("Nama berkas: ").strip()
    baseline = f"baseline-{nama.rsplit('.', 1)[0]}.txt"
    try:
        hash_sekarang = hash_berkas(nama)
    except FileNotFoundError:
        print(f"{nama} tidak ditemukan.")
        return
    try:
        with open(baseline) as f:
            hash_lama = f.read().strip()
    except FileNotFoundError:
        with open(baseline, "w") as f:
            f.write(hash_sekarang)
        print(f"Baseline disimpan ke {baseline}")
        return
    if hash_sekarang == hash_lama:
        print(f"AMAN: {nama} tidak berubah.")
    else:
        print(f"PERINGATAN: {nama} BERUBAH!")


def main():
    ports = muat_port()  # Soal 3
    while True:
        pilih = input("Pilih [1/2/3/0]: ").strip()
        if pilih == "1":
            if not ports:
                print("Belum ada port untuk dicek.")
            else:
                for p in ports:
                    print("Cek port", p)  # ganti dengan logika menu 1 milikmu
        elif pilih == "2":
            pass  # ganti dengan menu 2 milikmu
        elif pilih == "3":  # Soal 1
            cek_integritas()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")


main()# soal 3:program tetap jalan walau ports.txt tidak ada
# soal 1: hash SHA-256 dipakai untuk cek intergritas berkas
