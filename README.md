# Generator Soal Pertidaksamaan Linear

Aplikasi **Generator Soal Pertidaksamaan Linear** adalah program GUI (Graphical User Interface) berbasis Python yang dirancang untuk mempermudah guru, tutor, atau siswa dalam membuat dan mempelajari soal matematika mengenai daerah penyelesaian sistem pertidaksamaan linear dua variabel (SPtLDV).

Aplikasi ini dapat menggambar grafik koordinat kartesius, menampilkan arsiran daerah penyelesaian secara otomatis, serta memberikan kunci jawaban (sistem pertidaksamaan) secara langsung dari grafik yang tampil.

## Fitur Utama

- **✏️ Input Kustom (Editable)**: Anda dapat secara manual memasukkan angka titik potong sumbu Y dan sumbu X untuk dua buah garis lurus, kemudian memperbarui grafik seketika.
- **🎲 Acak Otomatis (Random Generator)**: Fitur yang sangat berguna jika Anda ingin membuat bank soal. Cukup klik satu tombol, dan aplikasi akan mengacak titik potong garis sehingga menghasilkan variasi soal baru yang masuk akal dan valid.
- **🔑 Kunci Jawaban Otomatis**: Secara *real-time*, aplikasi menyederhanakan dan mencetak persamaan garis dan sistem pertidaksamaan (contoh: `x + y <= 6`, `x >= 0`, dsb.) berdasarkan grafik yang sedang tampil.
- **💾 Export ke PNG**: Simpan grafik yang dihasilkan ke format gambar kualitas tinggi (.png) untuk langsung disisipkan ke dokumen Microsoft Word, soal ujian, presentasi PowerPoint, dsb.

## Persyaratan Sistem (Prerequisites)

Pastikan Python versi 3.x telah terinstal di komputer Anda. Anda juga memerlukan beberapa *library* eksternal Python. Jalankan perintah berikut di Terminal atau Command Prompt untuk menginstalnya:

```bash
pip install matplotlib numpy
```
*(Catatan: `tkinter` dan `math` biasanya sudah bawaan dari instalasi standar Python).*

## Cara Menjalankan

1. Buka Terminal / Command Prompt di direktori tempat file ini berada.
2. Jalankan perintah berikut:
   ```bash
   python generate_soal.py
   ```
3. Jendela aplikasi GUI akan langsung terbuka.

## Panduan Penggunaan Singkat

1. Perhatikan pada sisi kiri aplikasi, ada kotak isian untuk **Garis 1** dan **Garis 2**.
2. **Titik Potong Y (atas)** menentukan angka di sumbu vertikal.
3. **Titik Potong X (bawah)** menentukan angka di sumbu horizontal.
4. Ubah angka-angka tersebut, lalu klik tombol **Update Gambar** untuk melihat perubahannya pada grafik di sebelah kanan.
5. Gunakan **Acak Otomatis** untuk mendapatkan contoh instan tanpa perlu mengetik angka.
6. Saat Anda melihat gambar grafik yang bagus untuk dijadikan soal tes, periksa "Kunci Jawaban" di bagian bawah kiri untuk mencatat jawabannya.
7. Klik **Simpan Soal (.png)** dan pilih di folder mana Anda ingin menyimpan gambar grafiknya.

---
*Dibuat untuk membantu edukasi dan pembuatan soal Matematika secara otomatis.*
