
from utils import simpan_ke_file, baca_dari_file

catatan = []

def load_catatan():
    global catatan
    catatan = baca_dari_file("catatan.txt")

def tambah_catatan(judul, isi, kategori):
    catatan.append({
        "judul": judul,
        "isi": isi,
        "kategori": kategori
    })

def tampilkan_catatan():
    if not catatan:  
        print("\n⚠️ Belum ada catatan yang tersimpan.")
        return
    print("\n=== DAFTAR CATATAN ===")
    for i, note in enumerate(catatan, start=1):
        print(f"{i}. [{note['kategori']}] {note['judul']} - {note['isi']}")

def cari_catatan(keyword):
    hasil = []
    for note in catatan:
        if keyword.lower() in note["judul"].lower() or keyword.lower() in note["isi"].lower():
            hasil.append(note)
    return hasil

def hapus_catatan(index):
    if 0 <= index < len(catatan):
        catatan.pop(index)
        print("✅ Catatan berhasil dihapus.")
    else:
        print("⚠️ Nomor catatan tidak valid.")

def edit_catatan(index, judul_baru, isi_baru, kategori_baru):
    if 0 <= index < len(catatan):
        catatan[index]["judul"] = judul_baru
        catatan[index]["isi"] = isi_baru
        catatan[index]["kategori"] = kategori_baru
        print("✅ Catatan berhasil diperbarui.")
    else:
        print("⚠️ Nomor catatan tidak valid.")

def simpan_catatan():
    simpan_ke_file(catatan, "catatan.txt")
