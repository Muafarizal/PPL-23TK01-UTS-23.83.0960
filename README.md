# PPL-23TK01-UTS-23.83.0960
# 🤖 THE ULTIMATE AFK BOT
> **Automated System Control based on Zigzag Logic**

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Library](https://img.shields.io/badge/Library-PyAutoGUI-green?style=flat)
![Status](https://img.shields.io/badge/Status-Active-orange)

**The Ultimate AFK Bot** adalah skrip otomasi Python yang dirancang untuk mensimulasikan aktivitas pengguna (*User Activity Simulation*). Program ini dikembangkan dari logika dasar **Perulangan Linear (Zigzag Loop)** yang dimanipulasi untuk mengontrol input sistem operasi secara dinamis.

![Screenshot Demo](screenshot.png)
*(Screenshot program saat berjalan)*

---

## 🌟 FITUR UTAMA

Skrip ini menjalankan **3 tugas otomasi** sekaligus dalam satu siklus *loop*:

### 1️⃣ Auto-Scroll Reading Assistant
🔹 **Fungsi:** Menggulung layar dokumen/web secara otomatis (*Hands-free*).
   └─ 📜 **Logika Zigzag:** Menggunakan fase naik-turun angka untuk mengatur arah:
      * **Fase Turun:** Scroll ke bawah perlahan (Membaca).
      * **Fase Naik:** Scroll ke atas sedikit (Jeda visual).

### 2️⃣ Kinetic Mouse Keeper (Anti-Sleep)
🔹 **Fungsi:** Mencegah komputer masuk ke mode *Sleep* atau *Screen Saver*.
   └─ 🖱️ **Logika Zigzag:** Nilai variabel zigzag dikonversi menjadi koordinat jarak (*offset pixel*).
      * Menggerakkan kursor fisik ke Kiri dan Kanan.
      * Sistem mendeteksi ini sebagai aktivitas fisik hardware.

### 3️⃣ Interval Auto-Clicker
🔹 **Fungsi:** Menjaga sesi aplikasi tetap aktif (*Keep-Alive*).
   └─ ⏱️ **Logika Zigzag:** Memanfaatkan titik puncak (*Peak Value*) dari zigzag.
      * Saat nilai mencapai batas maksimum (20) ➔ **Lakukan Klik Kiri**.
      * Berfungsi sebagai pemicu (*trigger*) berkala.

---

## 🛠️ INSTALASI & PERSIAPAN

Pastikan Anda sudah menginstall **Python 3.x**.

**1. Clone Repository**
```bash
git clone [https://github.com/username-anda/afk-bot.git](https://github.com/username-anda/afk-bot.git)
cd afk-bot
