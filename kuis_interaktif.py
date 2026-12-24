# kuis_interaktif.py
# Setiap soal adalah tuple: (pertanyaan, jawaban_benar)
import random

DAFTAR_SOAL = [
    ("Siapa nama pemimpin perang Nahawand :?", "nu'man bin muqarrin"),
    ("Siapa nama pemimpin perang Qadisiyah :?", "saad bin abi waqqas"),
    ("Di perang apa Kaum muslimin Berganti 3 kali pemimpin :?", "mu'tah"),
    ("Siapa nama sahabat yang menggabungkan seluruh ayat al-Qur'an menjadi satu mushaf :?", "utsman bin affan"),
    ("Siapa sahabat yang meruntuhkan kekaisaran persia :?", "saad bin abi wa'qqas"),
]


def ajukan_soal(nomor, pertanyaan, jawaban_benar):
    """Menampilkan satu soal. Mengembalikan True jika jawaban benar."""
    jawaban = input(f"Soal {nomor}: {pertanyaan} ").strip().lower()
    if jawaban == jawaban_benar:
        print("✅ Benar!\n")
        return True
    print(f"❌ Salah. Jawaban yang benar: {jawaban_benar}\n")
    return False


def hitung_nilai(skor, jumlah_soal):
    """Mengubah skor menjadi nilai skala 0-100."""
    return skor / jumlah_soal * 100


def simpan_hasil(nama, nilai):
    """Menambahkan hasil kuis ke file hasil_kuis.txt."""
    with open("hasil_kuis.txt", "a") as berkas:
        berkas.write(f"{nama},{nilai:.0f}\n")

def tampilkan_papan_skor():
    """Menampilkan papan skor dari file hasil_kuis.txt."""
    try:
        with open("hasil_kuis.txt", "r") as berkas:
            print("\n=== Papan Skor ===")
            for baris in berkas:
                nama, nilai = baris.strip().split(",")
                print(f"{nama}: {nilai}")
    except FileNotFoundError:
        print("\nBelum ada skor yang tersimpan.")

def tampilkan_pesan(nilai):
    if nilai >= 80:
       print("Maa syaa Allah, Luar biasa")

    elif nilai >= 60:
        print("Bagus,terus belajar")

    else:
        print("Ayo coba lagi")
def main():
    while True:
        print("\n=== Kuis Interaktif ===")
        print("1. Mulai Kuis")
        print("2. Lihat Papan Skor")
        print("3. Keluar")

        pilihan = input("pilih menu: ")

        if pilihan == "1":
            nama = input("Nama kamu: ").title()
            skor = 0
            for nomor, (pertanyaan, jawaban_benar) in enumerate(DAFTAR_SOAL, start=1):
                    if ajukan_soal(nomor, pertanyaan, jawaban_benar):
                        skor += 1     
            nilai = hitung_nilai(skor, len(DAFTAR_SOAL))
            print(f"{nama}, kamu benar {skor} dari {len(DAFTAR_SOAL)} soal.")
            print(f"Nilai akhir: {nilai:.0f}")
            simpan_hasil(nama, nilai)
            tampilkan_pesan(nilai)
            
        elif pilihan == "2":
            tampilkan_papan_skor()
        elif pilihan == "3":
            print("Terima kasih telah bermain!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")



if __name__ == "__main__":
    main()