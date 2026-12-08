## Judul Praktikum

Laporan Praktikum 10

# LAPORAN PRAKTIKUM MODUL 10
# DATA TERDISTRIBUSI MENGGUNAKAN YUGABYTEDB

- **Nama:** Apriliva Putri P
- **NIM:** 255410035
- **Kelas:** Informatika-1
- **Mata Kuliah:** Praktikum Sistem Terdistribusi dan Terdesentralisasi

---

# 1. TUJUAN PEMBELAJARAN

Tujuan dari praktikum Modul 10 adalah:

1. Memahami konsep dasar data terdistribusi.
2. Memahami penggunaan YugabyteDB sebagai distributed database.
3. Mampu melakukan instalasi dan konfigurasi YugabyteDB pada lingkungan Linux.
4. Memahami cara membuat cluster YugabyteDB yang terdiri dari tiga node.
5. Memahami konfigurasi penempatan data (*data placement*) pada cluster.
6. Memahami konsep sharding dan pembagian data ke dalam tablet.
7. Memahami mekanisme *range sharding* dan *hash sharding*.
8. Menganalisis proses pembacaan data menggunakan perintah EXPLAIN.
9. Membandingkan efektivitas range sharding dan hash sharding dalam pencarian data.

# 2. DASAR TEORI

## 2.1 Data Terdistribusi

Data terdistribusi merupakan metode pengelolaan data dengan menyimpan dan mengelola data pada beberapa komputer atau node yang saling terhubung dalam satu sistem. Penerapan data terdistribusi bertujuan meningkatkan skalabilitas dan ketersediaan data (*high availability*). Dengan sistem ini, pengelolaan data tidak hanya bergantung pada satu komputer, melainkan dapat dilakukan melalui beberapa node dalam sebuah cluster.

## 2.2 Distributed Database

Distributed database merupakan sistem basis data yang menyimpan dan mengelola data pada beberapa node yang saling terhubung melalui jaringan. Setiap node dapat berperan dalam penyimpanan maupun pemrosesan data. Sistem ini memungkinkan pembagian beban kerja sehingga pengelolaan data dapat dilakukan secara lebih fleksibel.

## 2.3 YugabyteDB

YugabyteDB merupakan distributed SQL database yang digunakan untuk mengelola data dalam lingkungan terdistribusi. YugabyteDB mendukung pengelolaan data melalui beberapa node dalam satu cluster. Pada praktikum ini, YugabyteDB digunakan untuk mempelajari proses pembuatan cluster, penempatan data, serta pembagian data menggunakan mekanisme sharding.

## 2.4 Cluster dan Node

Cluster merupakan sekumpulan node yang saling terhubung dan bekerja sebagai satu sistem. Node adalah masing-masing komputer atau instance yang menjadi bagian dari cluster. Dalam YugabyteDB, beberapa node dapat digabungkan untuk mendistribusikan penyimpanan dan pengelolaan data.

## 2.5 Data Placement

Data placement merupakan pengaturan penempatan data pada node dalam sebuah cluster. Pengaturan ini berkaitan dengan distribusi data dan toleransi terhadap kegagalan. Pada praktikum ini digunakan konfigurasi `fault_tolerance=zone` untuk mengatur toleransi kegagalan pada tingkat zona.

## 2.6 Sharding

Sharding merupakan proses membagi baris-baris tabel ke dalam beberapa bagian yang disebut tablet. Pada YugabyteDB, pemetaan baris ke tablet bersifat deterministik dan berdasarkan primary key. Dengan mekanisme ini, data dapat didistribusikan ke beberapa tablet dalam cluster sehingga proses akses data dapat dilakukan secara lebih terarah.

## 2.7 Range Sharding

Range sharding merupakan metode pembagian data berdasarkan rentang nilai primary key. Data dengan nilai yang berdekatan akan dikelompokkan ke dalam rentang tablet tertentu. Metode ini sesuai untuk pencarian data berdasarkan rentang nilai karena sistem dapat membaca bagian data yang sesuai dengan rentang yang diminta.

## 2.8 Hash Sharding

Hash sharding merupakan metode pembagian data dengan menggunakan fungsi hash. Nilai primary key diproses menggunakan fungsi hash untuk menentukan penempatan data pada tablet. Metode ini dapat membantu penyebaran data ke beberapa tablet, tetapi kurang sesuai untuk pencarian berdasarkan rentang nilai karena pembacaan dapat melibatkan seluruh tablet.

# 3. ALAT DAN BAHAN

1. Laptop atau PC.
2. Sistem operasi Windows.
3. WSL2 (Windows Subsystem for Linux).
4. Ubuntu 24.04 LTS.
5. YugabyteDB versi LTS.
6. Terminal Ubuntu.
7. Browser untuk mengakses YugabyteDB UI.
8. Koneksi internet untuk mengunduh YugabyteDB.

# 4. LANGKAH KERJA DAN PEMBAHASAN

## 4.1 Persiapan Lingkungan Linux

### Langkah 1. Memastikan WSL2 dan Ubuntu Berjalan

Sebelum melakukan instalasi YugabyteDB, lingkungan Linux dipersiapkan melalui WSL2. Pemeriksaan dilakukan menggunakan perintah berikut pada PowerShell:

```powershell
wsl --status
wsl --list --verbose
```

Perintah tersebut digunakan untuk melihat status WSL, distribusi Linux yang terpasang, serta versi WSL yang digunakan.

**Screenshot:**

<img src="Images/01.png" width="700">

**Penjelasan:**

Berdasarkan pemeriksaan, WSL2 digunakan sebagai lingkungan Linux pada Windows. Ubuntu 24.04 LTS digunakan sebagai sistem operasi untuk menjalankan YugabyteDB. Penggunaan Linux melalui WSL2 memungkinkan praktikum dilakukan tanpa harus mengganti sistem operasi utama komputer.

### Langkah 2. Memeriksa Versi Ubuntu dan Python

Pemeriksaan sistem operasi dan Python dilakukan menggunakan perintah:

```bash
lsb_release -a
python3 --version
```

**Screenshot:**

<img src="Images/02.png" width="700">

**Penjelasan:**

Pemeriksaan dilakukan untuk memastikan versi Ubuntu dan Python yang digunakan. Lingkungan praktikum menggunakan Ubuntu 24.04 LTS dengan Python bawaan sistem. Pemeriksaan ini diperlukan untuk memastikan lingkungan sudah siap sebelum melakukan instalasi YugabyteDB.

## 4.2 Instalasi dan Konfigurasi YugabyteDB

### Langkah 3. Mengunduh dan Mengekstrak YugabyteDB

YugabyteDB diunduh melalui situs resmi YugabyteDB dengan memilih versi LTS sesuai sistem operasi yang digunakan. Setelah proses unduhan selesai, file diekstrak dan ditempatkan pada direktori khusus.

Perintah yang digunakan untuk mengekstrak file:

```bash
tar -xvf yugabyte-2026.1.3.2-b1-linux-x86_64.tar.gz
```

**Screenshot:**

<img src="Images/03.png" width="700">

**Penjelasan:**

Pada tahap ini dilakukan ekstraksi file instalasi YugabyteDB. Hasil ekstraksi ditempatkan pada direktori `~/software/dbms/` agar file instalasi tersusun rapi dan mudah diakses ketika menjalankan perintah YugabyteDB.

### Langkah 4. Menjalankan post_install.sh

Setelah proses ekstraksi selesai, masuk ke direktori YugabyteDB dan jalankan perintah:

```bash
cd ~/software/dbms/yugabyte-2026.1.3.2
./bin/post_install.sh
```

**Screenshot:**

<img src="Images/04.png" width="700">

**Penjelasan:**

Perintah `post_install.sh` digunakan untuk menjalankan konfigurasi tambahan yang diperlukan setelah proses instalasi YugabyteDB. Proses ini memastikan komponen dan kebutuhan instalasi telah dipersiapkan dengan benar. Pada tahap ini instalasi berhasil apabila muncul keterangan `INSTALL PASSED`.

### Langkah 5. Mengatur Konfigurasi ulimit

Konfigurasi sistem dilakukan dengan membuka file `/etc/security/limits.conf` menggunakan perintah:

```bash
sudo nano /etc/security/limits.conf
```

Kemudian tambahkan konfigurasi berikut:

```text
*    -    core         unlimited
*    -    data         unlimited
*    -    fsize        unlimited
*    -    sigpending   119934
*    -    memlock      64
*    -    rss          unlimited
*    -    nofile       1048576
*    -    msgqueue     819200
*    -    stack        8192
*    -    cpu          unlimited
*    -    nproc        12000
*    -    locks        unlimited
```

Setelah konfigurasi disimpan, lakukan restart lingkungan WSL melalui PowerShell:

```powershell
wsl --shutdown
```

**Screenshot:**

<img src="Images/05.png" width="700">

**Penjelasan:**

Pengaturan `ulimit` dilakukan untuk menyesuaikan batas sumber daya sistem yang dibutuhkan YugabyteDB. Konfigurasi tersebut mencakup batas file, memori, proses, dan sumber daya lainnya. Setelah perubahan disimpan, WSL perlu dimatikan dan dijalankan kembali agar konfigurasi dapat diterapkan.

### Langkah 6. Mengatur Environment Variable

Setelah Ubuntu dibuka kembali, tambahkan direktori YugabyteDB ke dalam PATH menggunakan perintah:

```bash
export PATH="$HOME/software/dbms/yugabyte-2026.1.3.2/bin:$HOME/software/dbms/yugabyte-2026.1.3.2/postgres/bin:$HOME/software/dbms/yugabyte-2026.1.3.2/tools:$PATH"
```

Kemudian periksa versi YugabyteDB:

```bash
yugabyted version
```

**Screenshot:**

<img src="Images/06.png" width="700">

**Penjelasan:**

Environment variable PATH digunakan agar sistem dapat menemukan perintah dan program YugabyteDB tanpa harus menuliskan lokasi direktori secara lengkap. Pemeriksaan versi dilakukan untuk memastikan perintah `yugabyted` sudah dapat dijalankan melalui terminal.

## 4.3 Membuat Cluster YugabyteDB

### Langkah 7. Menjalankan Node 1

Cluster YugabyteDB dibuat menggunakan tiga node. Node pertama dijalankan menggunakan perintah:

```bash
yugabyted start --advertise_address=127.0.0.1 --base_dir=${HOME}/var/node1 --cloud_location=aws.us-east-2.us-east-2a
```

**Screenshot:**

<img src="Images/07.png" width="700">

**Penjelasan:**

Node pertama berfungsi sebagai node awal dalam pembentukan cluster YugabyteDB. Direktori penyimpanan data ditentukan melalui parameter `base_dir`, sedangkan `advertise_address` digunakan untuk menentukan alamat yang diumumkan oleh node. Lokasi cloud ditentukan melalui parameter `cloud_location`.

### Langkah 8. Menjalankan Node 2

Node kedua dijalankan menggunakan perintah:

```bash
yugabyted start --advertise_address=127.0.0.2 --base_dir=${HOME}/var/node2 --cloud_location=aws.us-east-2.us-east-2b --join 127.0.0.1
```

**Screenshot:**

<img src="Images/08.png" width="700">

**Penjelasan:**

Node kedua ditambahkan ke dalam cluster dengan menggunakan parameter `--join 127.0.0.1`. Parameter tersebut menghubungkan node kedua dengan node pertama yang telah berjalan. Node kedua menggunakan direktori penyimpanan dan alamat yang berbeda dari node pertama.

### Langkah 9. Menjalankan Node 3

Node ketiga dijalankan menggunakan perintah:

```bash
yugabyted start --advertise_address=127.0.0.3 --base_dir=${HOME}/var/node3 --cloud_location=aws.us-east-2.us-east-2c --join 127.0.0.1
```

**Screenshot:**

<img src="Images/09.png" width="700">

**Penjelasan:**

Node ketiga ditambahkan ke dalam cluster dengan menghubungkannya ke node pertama. Setelah node ketiga berhasil dijalankan, cluster YugabyteDB telah memiliki tiga node dengan direktori penyimpanan dan alamat masing-masing.

### Langkah 10. Mengatur Data Placement

Setelah ketiga node berjalan, konfigurasi data placement dilakukan menggunakan perintah:

```bash
yugabyted configure data_placement --base_dir=${HOME}/var/node1 --fault_tolerance=zone
```

**Screenshot:**

<img src="Images/10.png" width="700">

**Penjelasan:**

Konfigurasi data placement digunakan untuk mengatur penempatan data dalam cluster. Parameter `fault_tolerance=zone` menunjukkan bahwa pengaturan toleransi kegagalan dilakukan pada tingkat zona. Konfigurasi ini diterapkan dengan menggunakan direktori node pertama sebagai acuan.

### Langkah 11. Mengakses YugabyteDB UI

Setelah cluster aktif, antarmuka YugabyteDB dapat diakses melalui browser menggunakan alamat:

```text
http://localhost:15433
```

**Screenshot:**

<img src="Images/11.png" width="700">

**Penjelasan:**

YugabyteDB UI merupakan antarmuka berbasis web yang digunakan untuk melihat informasi cluster. Melalui tampilan ini, pengguna dapat memeriksa kondisi cluster dan informasi node yang telah dijalankan.

## 4.4 Pengujian Range Sharding

### Langkah 12. Membuat Tabel dengan Range Sharding

Range sharding merupakan metode pembagian data berdasarkan rentang nilai primary key. Pembuatan tabel dengan pembagian beberapa tablet dilakukan menggunakan perintah:

```sql
CREATE TABLE users (
    user_id INT,
    username VARCHAR,
    PRIMARY KEY (user_id ASC)
) SPLIT AT VALUES ((3), (6), (9));
```

**Screenshot:**

<img src="Images/12.png" width="700">

**Penjelasan:**

Perintah tersebut membuat tabel `users` dengan primary key `user_id` yang menggunakan urutan ascending. Bagian `SPLIT AT VALUES` digunakan untuk membagi tabel menjadi empat tablet berdasarkan nilai 3, 6, dan 9. Pembagian tersebut menghasilkan rentang data 1–3, 4–6, 7–9, serta 10 dan seterusnya.

### Langkah 13. Menguji Range Sharding untuk Seluruh Data

Pengujian pembacaan seluruh data dilakukan menggunakan perintah:

```sql
CREATE TABLE user_range (
    id INT,
    name VARCHAR(50),
    PRIMARY KEY (id ASC)
);
```

```sql
INSERT INTO user_range VALUES
(1, 'user range 1'),
(2, 'user range 2'),
(3, 'user range 3'),
(4, 'user range 4'),
(5, 'user range 5'),
(6, 'user range 6');
```

```sql
INSERT INTO users VALUES
(1, 'user 1'),
(2, 'user 2'),
(3, 'user 3'),
(4, 'user 4'),
(5, 'user 5'),
(6, 'user 6');
```

```sql
SELECT * FROM yb_table_properties('user_range'::regclass);
```


```sql
SELECT * FROM yb_table_properties('users'::regclass);
```

**Screenshot:**

<img src="Images/13.png" width="700">

**Penjelasan:**

Pada tahap ini dilakukan pengujian Range Sharding dengan membaca seluruh data pada tabel `user_range` menggunakan perintah EXPLAIN ANALYZE. Sebelum pengujian dilakukan, tabel `user_range` dibuat dan diisi dengan enam data. Hasil pemeriksaan menunjukkan bahwa tabel `user_range` memiliki satu tablet, sedangkan tabel `users` yang dibuat menggunakan perintah SPLIT AT VALUES memiliki empat tablet.

Berdasarkan hasil EXPLAIN, database menggunakan metode Seq Scan untuk membaca seluruh isi tabel `user_range`. Nilai Storage Rows Scanned menunjukkan sebanyak 6 baris data berhasil dipindai, dengan Execution Time sebesar 4.253 ms. Hasil ini menunjukkan bahwa query pembacaan seluruh data berhasil dijalankan.


### Langkah 14. Menguji Range Sharding untuk Satu Baris

Pengujian pencarian satu baris dilakukan menggunakan perintah:

```sql
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id=1;
```

**Screenshot:**

<img src="Images/14.png" width="700">

**Penjelasan:**

Pengujian ini dilakukan untuk mengetahui proses pencarian satu data pada tabel `user_range` berdasarkan nilai primary key, yaitu `id = 1`. Berdasarkan hasil EXPLAIN ANALYZE, database menggunakan metode Index Scan dengan memanfaatkan indeks `user_range_pkey`. Hasil pengujian menunjukkan bahwa satu baris data berhasil ditemukan dengan Storage Rows Scanned sebanyak 1 baris dan Execution Time sebesar 9.368 ms. Hal ini menunjukkan bahwa pencarian data berdasarkan primary key dapat dilakukan melalui indeks tabel.

### Langkah 15. Menguji Range Sharding Berdasarkan Rentang Data

Pengujian pencarian data berdasarkan rentang dilakukan menggunakan perintah:

```sql
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id > 2 and id < 6;
```

**Screenshot:**

<img src="Images/15.png" width="700">

**Penjelasan:**

Pengujian ini dilakukan untuk mengetahui proses pencarian data berdasarkan rentang nilai pada tabel `user_range`, yaitu data dengan kondisi `id > 2 AND id < 6`. Berdasarkan hasil EXPLAIN ANALYZE, database menggunakan metode Index Scan dengan memanfaatkan indeks `user_range_pkey`. Hasil pengujian menunjukkan bahwa sebanyak 3 baris data berhasil dipindai, yaitu data dengan ID 3, 4, dan 5. Nilai Storage Rows Scanned adalah 3 baris dengan Execution Time sebesar 29.669 ms. Hal ini menunjukkan bahwa pencarian data berdasarkan rentang nilai berhasil dilakukan menggunakan indeks primary key.

## 4.5 Pengujian Hash Sharding

### Langkah 16. Menguji Hash Sharding untuk Seluruh Data

Sebelum melakukan pengujian Hash Sharding, dibuat terlebih dahulu tabel `user_hash` dengan menggunakan primary key bertipe HASH. Tahap ini merupakan persiapan tambahan karena tabel tersebut belum tersedia pada database.

**1. Membuat Tabel Hash Sharding**

```sql
CREATE TABLE user_hash (
    Val INT,
    PRIMARY KEY (Val HASH)
);
```

**2. Memasukkan Data ke Tabel**

```sql
INSERT INTO user_hash VALUES
(1), (2), (3), (4), (5), (6);
```

**3. Memeriksa Data**

```sql
SELECT * FROM user_hash;
```

**4. Menguji Pembacaan Seluruh Data**

Pengujian pembacaan seluruh data pada tabel `user_hash` dilakukan menggunakan perintah:

```sql
EXPLAIN (ANALYZE, DIST, COSTS OFF)
SELECT * FROM user_hash;
```

**Screenshot:**

<img src="Images/16.png" width="700">

**Penjelasan:**

Pengujian ini dilakukan untuk mengetahui proses pembacaan seluruh data pada tabel `user_hash` yang menggunakan metode Hash Sharding. Perintah EXPLAIN ANALYZE digunakan untuk menampilkan informasi mengenai proses eksekusi query, termasuk metode pemindaian, jumlah permintaan pembacaan storage, jumlah baris yang dipindai, serta waktu eksekusi. Hasil pengujian digunakan untuk mengamati bagaimana database membaca seluruh data yang tersimpan pada tabel dengan mekanisme Hash Sharding.


### Langkah 17. Menguji Hash Sharding untuk Satu Baris

Pengujian pencarian satu baris dilakukan menggunakan perintah:

```sql
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE Val=1;
```

**Screenshot:**

<img src="Images/17.png" width="700">

**Penjelasan:**

Query tersebut digunakan untuk mencari data dengan nilai `Val` sama dengan 1. Pengujian ini bertujuan mengetahui proses pembacaan data ketika pencarian dilakukan berdasarkan satu nilai tertentu. Berdasarkan materi modul, hasil pembacaan untuk query satu baris adalah satu baris data.

### Langkah 18. Menguji Hash Sharding Berdasarkan Rentang Data

Pengujian pencarian berdasarkan rentang nilai dilakukan menggunakan perintah:

```sql
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE Val>2 AND Val<6;
```

**Screenshot:**

<img src="Images/18.png" width="700">

**Penjelasan:**

Query tersebut digunakan untuk mengambil data dengan nilai `Val` lebih besar dari 2 dan lebih kecil dari 6. Pada hash sharding, pembacaan berdasarkan rentang nilai dapat melibatkan seluruh tablet meskipun data yang dibutuhkan hanya berada pada rentang tertentu. Oleh karena itu, hash sharding kurang sesuai untuk kebutuhan pencarian data berdasarkan rentang nilai.

## 4.6 Menghentikan Cluster YugabyteDB

### Langkah 19. Menghentikan Node 3

Node ketiga dihentikan menggunakan perintah:

```bash
yugabyted stop --base_dir=${HOME}/var/node3
```

**Screenshot:**

<img src="Images/19.png" width="700">

**Penjelasan:**

Perintah tersebut digunakan untuk menghentikan proses YugabyteDB pada node ketiga. Parameter `base_dir` menunjukkan direktori penyimpanan yang digunakan oleh node tersebut.

### Langkah 20. Menghentikan Node 2 dan Node 1

Node kedua dan node pertama dihentikan menggunakan perintah:

```bash
yugabyted stop --base_dir=${HOME}/var/node2
yugabyted stop --base_dir=${HOME}/var/node1
```

**Screenshot:**

<img src="Images/20.png" width="700">

**Penjelasan:**

Setelah pengujian selesai, node kedua dan node pertama juga dihentikan. Penghentian dilakukan agar seluruh proses cluster YugabyteDB tidak lagi berjalan setelah praktikum selesai.

## 5. Tugas

### 5.1 Pengerjaan Praktikum Modul 10

Pengerjaan tugas dilakukan dengan mengikuti langkah 0–4 pada Modul 10 Praktikum Sistem Terdistribusi dan Terdesentralisasi. Setiap tahapan praktikum telah dilaksanakan dan dilengkapi dengan screenshot serta penjelasan hasil pengujian.

Praktikum meliputi instalasi YugabyteDB, konfigurasi cluster yang terdiri dari tiga node, pengujian Range Sharding, pengujian Hash Sharding, serta proses penghentian seluruh node.

### 5.2 Sertifikasi YugabyteDB University

Sesuai instruksi pada Modul 10, dilakukan akses ke platform [YugabyteDB University](https://university.yugabyte.com/) untuk mengikuti pembelajaran dan memperoleh sertifikasi.

Pada tahap ini, saya telah menyelesaikan salah satu program sertifikasi yang tersedia di YugabyteDB University dan berhasil memperoleh sertifikat sebagai bukti penyelesaian pembelajaran.

**Bukti Sertifikat:**

<img src="Images/Introduction%20to%20Distributed%20SQL.png" width="700">

<img src="Images/Introduction%20to%20YugabyteDB.png" width="700">

<img src="Images/YugabyteDB%20Managed%20Basics.png" width="700">


**Penjelasan:**

Sertifikat ini merupakan bukti bahwa saya telah mengikuti dan menyelesaikan program pembelajaran di YugabyteDB University. Melalui kegiatan ini, saya memperoleh tambahan pengetahuan mengenai teknologi YugabyteDB sebagai salah satu distributed SQL database yang mendukung pengelolaan data dalam sistem terdistribusi.

Sertifikat telah disertakan dalam repositori GitHub sebagai bukti penyelesaian tugas sertifikasi Modul 10.

# 6. ANALISIS HASIL PRAKTIKUM

Pada praktikum Modul 10 dilakukan penerapan data terdistribusi menggunakan YugabyteDB. Praktikum diawali dengan mempersiapkan lingkungan Linux melalui WSL2, melakukan instalasi YugabyteDB, serta mengatur konfigurasi sistem yang diperlukan. Setelah instalasi selesai, dibuat cluster yang terdiri dari tiga node dengan alamat dan direktori penyimpanan yang berbeda. Ketiga node tersebut kemudian dihubungkan menjadi satu cluster dan dilakukan pengaturan data placement dengan toleransi kegagalan pada tingkat zona.

Pengujian selanjutnya dilakukan untuk memahami mekanisme sharding pada YugabyteDB. Pada range sharding, data dibagi berdasarkan rentang nilai primary key. Hasil pengujian menunjukkan bahwa pembacaan seluruh data akan membaca semua baris, pencarian satu baris akan membaca satu baris, sedangkan pencarian berdasarkan rentang nilai hanya membaca data yang sesuai dengan rentang yang diminta. Dengan demikian, range sharding lebih sesuai untuk kebutuhan pencarian data berdasarkan rentang nilai.

Sementara itu, pada hash sharding, pembagian data dilakukan menggunakan fungsi hash. Hasil pengujian menunjukkan bahwa pembacaan seluruh data melibatkan seluruh tablet, sedangkan pencarian satu baris menghasilkan pembacaan satu baris. Namun, ketika dilakukan pencarian berdasarkan rentang nilai, pembacaan dapat melibatkan seluruh baris meskipun data yang dibutuhkan hanya berada pada rentang tertentu. Hal ini menunjukkan bahwa hash sharding kurang sesuai untuk kebutuhan pembacaan data berdasarkan rentang nilai.

Berdasarkan kedua pengujian tersebut, dapat diketahui bahwa pemilihan metode sharding perlu disesuaikan dengan kebutuhan akses data. Range sharding lebih sesuai untuk pencarian berdasarkan rentang nilai, sedangkan hash sharding dapat digunakan untuk menyebarkan data ke beberapa tablet. Praktikum ini memberikan gambaran mengenai bagaimana data didistribusikan dan bagaimana metode sharding memengaruhi proses pembacaan data dalam distributed database.

# 7. KESIMPULAN

Berdasarkan praktikum Modul 10 tentang Data Terdistribusi menggunakan YugabyteDB, dapat disimpulkan bahwa data terdistribusi merupakan metode pengelolaan data melalui beberapa node yang saling terhubung dalam satu cluster. YugabyteDB dapat digunakan untuk membangun cluster yang terdiri dari beberapa node serta mengatur penempatan data melalui konfigurasi data placement.

Selain itu, terdapat dua metode sharding yang dipelajari, yaitu range sharding dan hash sharding. Range sharding membagi data berdasarkan rentang nilai sehingga lebih sesuai untuk pencarian data berdasarkan rentang tertentu. Sementara itu, hash sharding membagi data menggunakan fungsi hash dan kurang sesuai untuk pencarian berdasarkan rentang nilai karena dapat melibatkan seluruh tablet dalam proses pembacaan. Dengan demikian, pemilihan metode sharding perlu disesuaikan dengan kebutuhan pengelolaan dan akses data.