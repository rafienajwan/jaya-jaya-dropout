# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding
Jaya Jaya Institut punya reputasi baik, tetapi angka dropout masih cukup tinggi. Masalah ini bukan cuma soal jumlah lulusan, tapi juga soal pengalaman belajar mahasiswa dan efektivitas program kampus. Karena itu proyek ini difokuskan pada deteksi dini: siapa yang berisiko dropout dan faktor apa yang paling sering muncul.

### Permasalahan Bisnis
1. Tingginya persentase mahasiswa dropout belum terdeteksi sejak awal.
2. Institusi belum memiliki alat monitoring visual untuk melihat pola performa mahasiswa.
3. Belum ada prototype sistem prediksi yang dapat dipakai staf akademik secara langsung.

### Cakupan Proyek
1. Data understanding dan exploratory data analysis pada dataset students' performance.
2. Data preparation untuk pemodelan klasifikasi risiko dropout.
3. Training dan evaluasi model machine learning.
4. Pembuatan dashboard monitoring performa mahasiswa.
5. Pembuatan prototype aplikasi prediksi berbasis Streamlit.
6. Penyusunan rekomendasi action items untuk institusi.

### Persiapan
Sumber data:
1. Dataset: students' performance (tersedia pada folder `students_performance/data.csv`).
2. Referensi: UCI Machine Learning Repository - Predict students' dropout and academic success.

Setup environment:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Business Dashboard
Dashboard dibuat untuk kebutuhan operasional tim akademik, jadi visual yang dipilih berfokus pada hal-hal yang memang dipakai saat mengambil keputusan. Visual utama yang digunakan:
1. Distribusi status mahasiswa (Dropout, Enrolled, Graduate).
2. Komparasi status terhadap faktor finansial (Debtor dan Tuition fees up to date).
3. Komparasi nilai akademik semester 2 berdasarkan status.

Dokumentasi dashboard:
1. Screenshot dashboard: `dashboard-monitoring.jpg`.

Jika reviewer ingin menggunakan Metabase, kredensial default yang dapat dipakai:
1. Email: `root@mail.com`
2. Password: `root123`

Catatan:
1. Jika menggunakan Metabase lokal, sertakan file `metabase.db.mv.db` pada folder submission.
2. Jika menggunakan Looker Studio/Tableau Public, tambahkan tautan publik dashboard pada bagian ini.

Link dashboard publik:
1. Dashboard URL: https://lookerstudio.google.com/reporting/55c47643-256e-4a84-84a4-6ffcf14b0c97

## Menjalankan Sistem Machine Learning
Prototype machine learning dibangun dengan Streamlit pada file `app.py` dan memanfaatkan model `model/dropout_model.joblib`.

Jalankan secara lokal:
```bash
streamlit run app.py
```

Fitur prototype:
1. Input data profil mahasiswa dan performa akademik.
2. Prediksi probabilitas risiko dropout.
3. Klasifikasi risiko (rendah, sedang, tinggi).
4. Rekomendasi tindak lanjut berdasarkan tingkat risiko.
5. Tab dashboard monitoring ringkas untuk kebutuhan pemantauan.

Deployment Streamlit Community Cloud:
1. Upload proyek ke repository GitHub.
2. Hubungkan repository pada Streamlit Community Cloud.
3. Gunakan file `requirements.txt` untuk instalasi dependency.
4. Set entry point ke `app.py`.

Link prototype Streamlit:
1. Prototype URL: https://jaya-jaya-dropout.streamlit.app/

## Conclusion
Hasil analisis menunjukkan pola yang cukup jelas: mahasiswa dengan performa akademik awal yang rendah dan kendala finansial cenderung memiliki risiko dropout lebih tinggi. Model klasifikasi yang digunakan memberikan performa baik pada data uji (akurasi 0.872 dan ROC-AUC 0.9219), sehingga layak dijadikan sistem peringatan dini. Bagi pihak kampus, dashboard membantu melihat kondisi ini tanpa perlu membaca data mentah satu per satu.

### Rekomendasi Action Items
1. Buat daftar pantau mingguan untuk mahasiswa dengan skor risiko tinggi, lalu tindak lanjuti dengan sesi konseling akademik.
2. Satukan pemantauan akademik dan finansial agar mahasiswa dengan masalah pembayaran tidak luput dari pendampingan.
3. Jalankan kelas penguatan untuk mata kuliah dasar pada semester awal.
4. Pasang notifikasi risiko di alur kerja dosen wali agar intervensi terjadi sebelum keterlambatan membesar.
5. Retrain model minimal setiap akhir semester agar prediksi tetap relevan dengan data terbaru.
