import sys
MAX_INT = 2147483647                       
KAPASITAS = 1000                           
nama = [list("beras"), list("minyak"), list("sabun"), list("telur")]   
harga = [68500.0, 38000.0, 24500.0, 29000.0]                           
stok = [[40, 25, 10, 60],                                              
        [30, 5, 0, 45]]                                                
PROMO, PAJAK, IMPOR = 1, 2, 4                                          
flag = [PROMO, PROMO | PAJAK, PAJAK, 0]
kali_menu = 0                                                          

def teks(arr):
    return "".join(arr)

def kapital(arr):                         
    hasil = arr[:]
    hasil[0] = chr(ord(hasil[0]) - 32)
    return hasil

def total(p):
    jumlah = 0
    for g in range(2):
        jumlah += stok[g][p]
    return jumlah

def tampil():
    print(f"{'Nama':<10}{'Harga':>10}{'Flag':>6}{'Total':>7}")
    for i in range(4):
        print(f"{teks(kapital(nama[i])):<10}{harga[i]:>10.2f}{flag[i]:>6}{total(i):>7}")
    for g in range(2):                     
        for p in range(4):
            print(f"{stok[g][p]:>5}", end="")
        print()

def cari(target):                          
    for i in range(4):
        if teks(nama[i]) == target:
            return i
    return -1

def bubble():                              
    idx = [0, 1, 2, 3]
    for i in range(3):
        for j in range(3 - i):
            if harga[idx[j]] > harga[idx[j + 1]]:
                idx[j], idx[j + 1] = idx[j + 1], idx[j]
    return idx

def selection():                           
    idx = [0, 1, 2, 3]
    for i in range(3):
        maks = i
        for j in range(i + 1, 4):
            if total(idx[j]) > total(idx[maks]):
                maks = j
        idx[i], idx[maks] = idx[maks], idx[i]
    return idx

def ubah_stok():                           
    p = int(input("Produk (1-4): ")) - 1
    g = int(input("Gudang (1-2): ")) - 1
    tambah = int(input("Tambah/kurang stok: "))
    baru = stok[g][p] + tambah
    if baru > MAX_INT:
        print("Melebihi batas int 32-bit!")
    elif baru > KAPASITAS:
        print("Melebihi kapasitas gudang (", KAPASITAS, ")!")
    elif baru < 0:
        print("Stok tidak cukup!")
    else:
        stok[g][p] = baru
        print("Stok sekarang:", baru)

def faktorial(n, tingkat):                 
    spasi = "  " * tingkat
    print(f"{spasi}masuk faktorial({n})  alamat frame: {hex(id(sys._getframe()))}")
    if n <= 1:                             
        hasil = 1
    else:
        hasil = n * faktorial(n - 1, tingkat + 1)
    print(f"{spasi}keluar faktorial({n}) = {hasil}")
    return hasil

def demo():
    print("--- Casting eksplisit ---")
    print("int(3.99) =", int(3.99), "| float(5) =", float(5), "| 7 / 2 =", 7 / 2)
    print("--- Casting implisit ---")
    print("5 + 2.5 =", 5 + 2.5, "(int otomatis jadi float) | True + 1 =", True + 1)
    print("--- Hierarki operator ---")
    print("2 + 3 * 4 =", 2 + 3 * 4, "| (2 + 3) * 4 =", (2 + 3) * 4)
    print("--- Floating point ---")
    s = 0.0
    for _ in range(10):
        s += 0.1
    print("0.1 x 10 == 1.0 ?", s == 1.0, "| pakai epsilon:", abs(s - 1.0) < 0.000001)
    print("--- Bitwise + logika ---")
    f = flag[1]
    layak = (f & PROMO) != 0 and (f & PAJAK) != 0 or total(1) < 5
    print("Flag produk 2 =", format(f, "03b"))
    print("Promo DAN pajak ATAU stok < 5 ?", layak)
    print("tambah impor (|):", format(f | IMPOR, "03b"),
          "| balik promo (^):", format(f ^ PROMO, "03b"),
          "| geser kiri (<<):", format(f << 1, "03b"))
    print("--- Rekursi & call stack ---")
    n = 0
    while n < 1 or n > 20:                 
        n = int(input("Hitung n! (1-20): "))
    hasil = faktorial(n, 0)
    print(f"{n}! = {hasil}")
    if hasil > MAX_INT:                    
        print("Lebih besar dari batas int 32-bit!")

while True:                                
    kali_menu += 1
    print(f"\n--- MENU (ke-{kali_menu}) ---")
    print("1.Tampil 2.Cari 3.Urut harga 4.Urut stok 5.Ubah stok 6.Demo 0.Keluar")

    label = "ULANG"                        
    while label == "ULANG":
        pilih = input("Pilih: ")
        if pilih in ["0", "1", "2", "3", "4", "5", "6"]:
            label = "LANJUT"
        else:
            print("Salah input!")
    pilih = int(pilih)
    if pilih == 1:
        tampil()
    elif pilih == 2:
        i = cari(input("Nama produk: ").lower())
        print("Ketemu di nomor", i + 1) if i >= 0 else print("Tidak ada")
    elif pilih == 3:
        for i in bubble():
            print(teks(nama[i]), harga[i])
    elif pilih == 4:
        for i in selection():
            print(teks(nama[i]), total(i))
    elif pilih == 5:
        ubah_stok()
    elif pilih == 6:
        demo()
    else:
        print("Selesai.")
        break