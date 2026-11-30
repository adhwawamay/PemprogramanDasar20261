# PROGRAM TOKO MINI (versi sederhana)
# Jalankan: python3 toko_sederhana.py

MAX_INT = 2147483647          # batas int 32-bit
# ---------- DATA ----------
nama = [list("beras"), list("minyak"), list("sabun"), list("telur"), list("kopi")]  # array char
harga = [68500.0, 38000.0, 24500.0, 29000.0, 21750.5]                               # array 1D
stok = [[40, 25, 10, 60, 15],        # matriks 2D: baris = gudang, kolom = produk
        [30, 5, 0, 45, 20],
        [55, 12, 8, 30, 3]]
PROMO, PAJAK, IMPOR, RUSAK = 1, 2, 4, 8                                              # flag bitwise
flag = [PROMO, PROMO | PAJAK, PAJAK | IMPOR, RUSAK, PAJAK]
jumlah_menu = 0               # variabel yang berubah selama program jalan
# ---------- FUNGSI ----------
def huruf_besar_awal(arr):
    """Ubah huruf pertama jadi kapital (manipulasi char array)."""
    hasil = arr[:]
    if 'a' <= hasil[0] <= 'z':
        hasil[0] = chr(ord(hasil[0]) - 32)
    return hasil

def ke_teks(arr):
    return "".join(arr)

def baca_angka(pesan, kecil, besar):
    """Input angka. Memakai label ala goto."""
    label = "ULANG"
    while True:
        if label == "ULANG":
            try:
                x = int(input(pesan))
            except ValueError:
                label = "SALAH"
                continue
            label = "OK" if kecil <= x <= besar else "SALAH"
        elif label == "SALAH":
            print("Input salah, coba lagi.")
            label = "ULANG"
        else:
            return x

def total_stok(p):
    total = 0
    for g in range(3):
        total += stok[g][p]
    return total

def tampil():
    print("=" * 60)
    print(f"{'No':<4}{'Nama':<10}{'Harga':>12}{'Flag':>6}{'Total':>8}")
    print("-" * 60)
    for i in range(5):
        print(f"{i + 1:<4}{ke_teks(huruf_besar_awal(nama[i])):<10}{harga[i]:>12.2f}{flag[i]:>6}{total_stok(i):>8}")
    print("=" * 60)
    print("Stok per gudang:")
    for g in range(3):                       # nested loop
        print(f"Gudang {g + 1}:", end=" ")
        for p in range(5):
            print(f"{stok[g][p]:>4}", end="")
        print()

def cari_linear(target):
    for i in range(5):
        if ke_teks(nama[i]) == target:
            return i
    return -1

def urut_bubble():
    """Urut harga murah -> mahal."""
    idx = [0, 1, 2, 3, 4]
    for i in range(4):
        for j in range(4 - i):
            if harga[idx[j]] > harga[idx[j + 1]]:
                idx[j], idx[j + 1] = idx[j + 1], idx[j]
    return idx

def urut_selection():
    """Urut total stok banyak -> sedikit."""
    idx = [0, 1, 2, 3, 4]
    for i in range(4):
        maks = i
        for j in range(i + 1, 5):
            if total_stok(idx[j]) > total_stok(idx[maks]):
                maks = j
        idx[i], idx[maks] = idx[maks], idx[i]
    return idx

def faktorial(n):
    """Rekursi. Base case: n <= 1."""
    if n <= 1:
        return 1
    return n * faktorial(n - 1)

def ubah_stok():
    p = baca_angka("Nomor produk (1-5): ", 1, 5) - 1
    g = baca_angka("Nomor gudang (1-3): ", 1, 3) - 1
    tambah = baca_angka("Tambah/kurang stok: ", -1000, 1000)
    baru = stok[g][p] + tambah
    if baru < 0:
        print("Stok tidak cukup!")
    elif baru > MAX_INT:                     # cek batas tipe data
        print("Melebihi batas int!")
    else:
        stok[g][p] = baru
        print("Stok sekarang:", baru)

def menu_flag():
    p = baca_angka("Nomor produk (1-5): ", 1, 5) - 1
    print("Flag sekarang:", format(flag[p], "04b"))
    print("1.Promo 2.Pajak 3.Impor 4.Rusak")
    bit = 1 << (baca_angka("Pilih fitur (1-4): ", 1, 4) - 1)
    flag[p] ^= bit                           # balik nilai bit
    print("Flag baru    :", format(flag[p], "04b"))
    if (flag[p] & bit) != 0:
        print("Fitur AKTIF")
    else:
        print("Fitur MATI")

def menu_hitung():
    # casting
    print("7 / 2        =", 7 / 2)
    print("7 // 2       =", 7 // 2)
    print("int(3.99)    =", int(3.99))
    print("float(5)     =", float(5))
    # operator (kali dulu, baru tambah)
    print("2 + 3 * 4    =", 2 + 3 * 4)
    print("(2 + 3) * 4  =", (2 + 3) * 4)
    # floating point
    s = 0.0
    for _ in range(10):
        s += 0.1
    print("0.1 x 10     =", s, "-> sama dengan 1.0?", s == 1.0)
    print("pakai epsilon:", abs(s - 1.0) < 0.000001)
    # rekursi + cek batas
    n = baca_angka("Hitung n! (1-20): ", 1, 20)
    hasil = faktorial(n)
    print(f"{n}! = {hasil}")
    if hasil > MAX_INT:
        print("(lebih besar dari batas int 32-bit)")

# ---------- PROGRAM UTAMA ----------
while True:                                  # do-while: dijalankan minimal 1x
    jumlah_menu += 1
    print(f"\n=== MENU TOKO (ke-{jumlah_menu}) ===")
    print("1.Tampil  2.Cari  3.Urut harga  4.Urut stok")
    print("5.Ubah stok  6.Flag  7.Hitung  0.Keluar")
    pilih = baca_angka("Pilih: ", 0, 7)

    if pilih == 1:
        tampil()
    elif pilih == 2:
        i = cari_linear(input("Nama produk: ").strip().lower())
        print("Ketemu di nomor", i + 1 if i >= 0 else "-> tidak ada")
    elif pilih == 3:
        for i in urut_bubble():
            print(ke_teks(nama[i]), harga[i])
    elif pilih == 4:
        for i in urut_selection():
            print(ke_teks(nama[i]), total_stok(i))
    elif pilih == 5:
        ubah_stok()
    elif pilih == 6:
        menu_flag()
    elif pilih == 7:
        menu_hitung()
    if pilih == 0:
        print("Selesai.")
        break
