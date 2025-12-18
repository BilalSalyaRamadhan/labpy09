Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

Latihan:
txt = 'Hello World'

# 1. Hitung jumlah karakter
jumlah_karakter = len(txt)
print(jumlah_karakter)  # 11

# 2. Ambil karakter terakhir
karakter_terakhir = txt[-1]
print(karakter_terakhir)  # d

# 3. Ambil karakter index ke-2 sampai index ke-4 (llo)
substring = txt[2:5]
print(substring)  # llo

# 4. Hilangkan spasi pada text (HelloWorld)
tanpa_spasi = txt.replace(" ", "")
print(tanpa_spasi)

# 5. Ubah text menjadi huruf besar
huruf_besar = txt.upper()
print(huruf_besar)

# 6. Ubah text menjadi huruf kecil
huruf_kecil = txt.lower()
print(huruf_kecil)

# 7. Ganti karakter H dengan karakter J
ganti_karakter = txt.replace("H", "J")
print(ganti_karakter)

# 8. Lengkapi kode
Input:
umur = 24
txt = 'Hello, nama saya john, dan umur saya adalah {} tahun'

print(txt.format(umur))

Output:
Hello, nama saya john, dan umur saya adalah 24 tahun