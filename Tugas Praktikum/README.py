Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

Latihan:
memahami dasar-dasar manipulasi string pada bahasa pemrograman Python, seperti menghitung panjang string, mengambil karakter tertentu, mengubah format teks, serta menggunakan format string.

1. Deklarasi String

txt = 'Hello World'

Variabel txt berisi sebuah string dengan nilai "Hello World" yang akan digunakan pada seluruh latihan.

2. Menghitung Jumlah Karakter

len(txt)

Fungsi len() digunakan untuk menghitung jumlah karakter dalam string, termasuk spasi.
Pada string "Hello World", jumlah karakternya adalah 11.

3. Mengambil Karakter Terakhir

txt[-1]

Index -1 digunakan untuk mengambil karakter terakhir dari string.
Hasilnya adalah huruf d.

4. Mengambil Karakter Index ke-2 sampai ke-4

txt[2:5]

Python menggunakan zero-based indexing, sehingga:
- Index ke-2 = l
- Index ke-4 = o
Batas akhir (5) tidak ikut diambil, sehingga hasilnya adalah llo.

5. Menghilangkan Spasi pada String

txt.replace(" ", "")

Method replace() digunakan untuk mengganti spasi (" ") dengan string kosong ("").
Hasilnya menjadi HelloWorld.

6. Mengubah String Menjadi Huruf Besar

txt.upper()

Method upper() mengubah seluruh karakter string menjadi huruf kapital.
Hasilnya: HELLO WORLD.

7. Mengubah String Menjadi Huruf Kecil

txt.lower()

Method lower() mengubah seluruh karakter string menjadi huruf kecil.
Hasilnya: hello world.

8. Mengganti Karakter Tertentu

txt.replace("H", "J")

Method replace() juga dapat digunakan untuk mengganti karakter tertentu.
Pada contoh ini, huruf H diganti dengan J, sehingga hasilnya adalah Jello World.

9. Format String Menggunakan .format()
Input

umur = 24
txt = 'Hello, nama saya john, dan umur saya adalah {} tahun'
print(txt.format(umur))

Method .format() digunakan untuk memasukkan nilai variabel ke dalam string.
Tanda {} akan digantikan dengan nilai dari variabel umur.

Output:

Hello, nama saya john, dan umur saya adalah 24 tahun