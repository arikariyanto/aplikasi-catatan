
from note_manager import load_catatan, tambah_catatan, tampilkan_catatan, cari_catatan, hapus_catatan, edit_catatan, simpan_catatan

def header():
    print("="*45)
    print("        📒 SISTEM CATATAN PRIBADI        ")
    print("="*45)

load_catatan()

while True:
    header()
    print("1. Tambah Catatan")
    print("2. Tampilkan Catatan")
    print("3. Cari Catatan")
    print("4. Edit Catatan")
    print("5. Hapus Catatan")
    print("6. Keluar")
    print("="*45)

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        judul = input("Masukkan judul: ")
        isi = input("Masukkan isi catatan: ")
        kategori = input("Masukkan kategori (Pribadi/Kerja/Sekolah): ")
        tambah_catatan(judul, isi, kategori)

    elif pilihan == "2":
        tampilkan_catatan()

    elif pilihan == "3":
        keyword = input("Masukkan kata kunci: ")
        hasil = cari_catatan(keyword)
        if hasil:
            print("\nHasil pencarian:")
            for h in hasil:
                print(f"- [{h['kategori']}] {h['judul']}: {h['isi']}")
        else:
            print("❌ Catatan tidak ditemukan.")

    elif pilihan == "4":
        tampilkan_catatan()
        if not input("Ingin lanjut edit? (y/n): ").lower().startswith("y"):
            continue
        idx = int(input("Pilih nomor catatan yang ingin diedit: ")) - 1
        judul_baru = input("Masukkan judul baru: ")
        isi_baru = input("Masukkan isi baru: ")
        kategori_baru = input("Masukkan kategori baru: ")
        edit_catatan(idx, judul_baru, isi_baru, kategori_baru)

    elif pilihan == "5":
        tampilkan_catatan()
        if not input("Ingin lanjut hapus? (y/n): ").lower().startswith("y"):
            continue
        idx = int(input("Pilih nomor catatan yang ingin dihapus: ")) - 1
        hapus_catatan(idx)

    elif pilihan == "6":
        simpan_catatan()
        print("✅ Semua catatan tersimpan. Keluar program...")
        break

    else:
        print("⚠️ Pilihan menu tidak valid! Silakan pilih 1-6.")
