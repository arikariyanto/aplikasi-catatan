
def simpan_ke_file(data, filename):
    with open(filename, "w") as f:
        for note in data:
            f.write(f"{note['judul']}|{note['isi']}|{note['kategori']}\n")  

def baca_dari_file(filename):
    catatan = []
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 3:
                    judul, isi, kategori = parts
                    catatan.append({"judul": judul, "isi": isi, "kategori": kategori})
    except FileNotFoundError:
        return []
    return catatan
