# LAPORAN PRAKTIKUM MODUL 9
# ARSITEKTUR MICROSERVICES UNTUK SISTEM TERDISTRIBUSI: GRAPHQL DAN gRPC

- **Nama:** Apriliva Putri P
- **NIM:** 255410035
- **Kelas:** Informatika-1
- **Mata Kuliah:** Praktikum Sistem Terdistribusi dan Terdesentralisasi

---

# 1. TUJUAN PEMBELAJARAN

Tujuan dari praktikum Modul 9 adalah:

1. Memahami konsep arsitektur Microservices dalam sistem terdistribusi.
2. Memahami mekanisme komunikasi client dan server menggunakan GraphQL.
3. Memahami cara kerja GraphQL dalam mengambil data dari database.
4. Mampu membuat GraphQL endpoint menggunakan Python.
5. Mampu membuat GraphQL client untuk mengakses data dari server.
6. Memahami konsep komunikasi menggunakan gRPC dan Protocol Buffers.
7. Mampu membuat file `service.proto` dan melakukan kompilasi menjadi kode Python.
8. Mampu membuat gRPC server yang terhubung dengan database SQLite.
9. Mampu membuat gRPC client untuk mengambil data berdasarkan ID tertentu.
10. Membandingkan mekanisme komunikasi GraphQL dan gRPC dalam sistem terdistribusi.

# 2. DASAR TEORI

## 2.1 Microservices

Microservices merupakan salah satu arsitektur perangkat lunak yang membagi aplikasi menjadi beberapa layanan kecil yang dapat dikembangkan dan dijalankan secara terpisah. Setiap layanan memiliki fungsi tertentu dan dapat berkomunikasi dengan layanan lainnya melalui jaringan.

Dalam arsitektur ini, frontend berfungsi sebagai bagian yang berinteraksi langsung dengan pengguna, sedangkan backend menyediakan layanan yang dibutuhkan oleh frontend. Komunikasi antara keduanya dapat menggunakan REST API, GraphQL, maupun gRPC. Pada praktikum ini, digunakan GraphQL dan gRPC untuk memahami mekanisme komunikasi antar layanan.

## 2.2 GraphQL

GraphQL merupakan spesifikasi query language untuk API yang memungkinkan client menentukan data yang ingin diambil dari server. Client dapat mengirim query dengan memilih field tertentu sesuai kebutuhan, sehingga server hanya mengembalikan data yang diminta.

GraphQL memiliki konsep schema yang digunakan untuk mendefinisikan tipe data dan operasi yang tersedia. Melalui schema tersebut, client dapat mengetahui data apa saja yang dapat diminta dari server.

## 2.3 GraphQL Server

GraphQL server merupakan layanan yang menerima query dari client, memproses permintaan, mengambil data dari sumber penyimpanan, dan mengembalikan hasil sesuai field yang diminta.

Pada praktikum ini, GraphQL server dibuat menggunakan Python dengan library Strawberry. Server digunakan untuk menyediakan endpoint yang dapat diakses oleh GraphQL client maupun melalui GraphQL Explorer pada browser.

## 2.4 GraphQL Client

GraphQL client merupakan program yang digunakan untuk mengirim query kepada GraphQL server dan menerima hasilnya. Client dapat menentukan field data yang ingin diambil melalui query GraphQL.

Pada praktikum ini, GraphQL client dibuat menggunakan library `gql` untuk melakukan komunikasi dengan server melalui HTTP.

## 2.5 gRPC

gRPC merupakan mekanisme komunikasi antar aplikasi atau layanan menggunakan Remote Procedure Call (RPC). Melalui gRPC, client dapat memanggil method yang tersedia pada server melalui jaringan.

gRPC menggunakan definisi layanan yang terstruktur sehingga komunikasi antara client dan server dilakukan berdasarkan method, request, dan response yang telah ditentukan.

## 2.6 Protocol Buffers

Protocol Buffers atau Protobuf merupakan format serialisasi data yang digunakan untuk menyusun dan mengirimkan data secara terstruktur. Pada gRPC, struktur pesan dan layanan didefinisikan melalui file `.proto`.

File tersebut kemudian dikompilasi untuk menghasilkan kode Python yang digunakan pada sisi server dan client. Kode hasil kompilasi menyediakan definisi pesan, stub, serta fungsi pendukung komunikasi gRPC.

## 2.7 SQLite

SQLite merupakan sistem manajemen database relasional yang menyimpan data dalam sebuah file. SQLite tidak memerlukan server database terpisah sehingga dapat digunakan secara langsung oleh aplikasi.

Pada praktikum ini, database `departemen-sdm.db` yang telah digunakan pada tugas sebelumnya digunakan kembali sebagai sumber data GraphQL dan gRPC.

## 2.8 Tipe Data Database

Tipe data yang digunakan pada tabel produk meliputi:

| Tipe Data | Fungsi |
|---|---|
| INT | Menyimpan bilangan bulat. |
| CHAR | Menyimpan data karakter dengan panjang tertentu. |
| VARCHAR | Menyimpan data teks dengan panjang bervariasi. |
| BOOLEAN | Menyimpan nilai benar atau salah. |
| FLOAT | Menyimpan bilangan desimal. |

Struktur tabel produk tersebut digunakan sebagai dasar dalam pembuatan GraphQL schema dan file Protocol Buffers pada tugas Modul 9.

## 2.9 Perbedaan GraphQL dan gRPC

GraphQL digunakan untuk mengakses data melalui query yang dapat disesuaikan oleh client. Client dapat menentukan field yang ingin diambil dari server. GraphQL umumnya menggunakan JSON dalam pertukaran data.

Sementara itu, gRPC menggunakan method yang telah didefinisikan pada file `.proto` untuk melakukan komunikasi antara client dan server. gRPC menggunakan Protocol Buffers sebagai format serialisasi data sehingga struktur request dan response ditentukan secara jelas.

# 3. ALAT DAN BAHAN

1. Laptop atau PC dengan sistem operasi Windows.
2. Visual Studio Code.
3. PowerShell.
4. Python.
5. `uv`.
6. Database SQLite `departemen-sdm.db`.
7. Library Strawberry GraphQL.
8. Library `gql`.
9. Library `grpcio`.
10. Library `grpcio-tools`.
11. Browser untuk menguji GraphQL Explorer.

# 4. LANGKAH KERJA DAN PEMBAHASAN

## 4.1 Persiapan Source Code dan Database

### Langkah 1. Memastikan source code dan database tersedia

Source code dan database dari praktikum sebelumnya digunakan kembali. Database yang digunakan adalah:

```text
departemen-sdm.db
```

Database tersebut memiliki tabel `sdm` bawaan dan tabel `produk` yang telah dibuat pada tugas sebelumnya. Tabel `produk` digunakan untuk mengerjakan tugas GraphQL dan gRPC karena memiliki tipe data INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT.

Struktur folder project yang digunakan dalam Modul 9 adalah:

```text
src/
├── graphql/
│   ├── server/
│   └── client/
│
└── grpc/
    ├── server/
    └── client/
```

Folder `graphql` digunakan untuk menyimpan program GraphQL server dan client, sedangkan folder `grpc` digunakan untuk menyimpan program gRPC server, client, serta file Protocol Buffers.

**Screenshot:**

<img src="Images/01.png" width="700">

**Penjelasan:**

Pada tahap ini dipastikan source code dan database dari praktikum sebelumnya tersedia. Database tersebut digunakan kembali agar praktikum Modul 9 dapat melanjutkan pengerjaan sebelumnya tanpa membuat database baru. Folder server dan client dipisahkan untuk memudahkan pengelolaan source code dan lingkungan Python pada masing-masing bagian.

### Langkah 2. Memastikan database SQLite yang digunakan

Database yang digunakan dalam praktikum ini adalah `departemen-sdm.db`. Database tersebut memiliki tabel `produk` yang telah dibuat pada praktikum sebelumnya.

Struktur tabel produk yang digunakan sebagai acuan:

| Kolom | Tipe Data | Keterangan |
|---|---|---|
| `id` | INT | Primary key |
| `kode_produk` | CHAR | Kode produk |
| `nama_produk` | VARCHAR | Nama produk |
| `tersedia` | BOOLEAN | Status ketersediaan |
| `harga` | FLOAT | Harga produk |

Database diletakkan pada folder server GraphQL dan gRPC agar masing-masing program dapat mengakses database yang digunakan.

**Screenshot:**

<img src="Images/02.png" width="700">

**Penjelasan:**

Pemeriksaan database dilakukan untuk memastikan file database tersedia dan tabel produk dapat digunakan. Tabel tersebut menjadi sumber data dalam pembuatan GraphQL endpoint dan gRPC service. Penggunaan database yang sama memungkinkan kedua teknologi mengakses data yang telah dibuat pada tugas sebelumnya.

> Catatan: Sesuaikan nama tabel dan kolom dengan database SQLite yang benar-benar digunakan apabila terdapat perbedaan.

---

## 4.2 GraphQL

GraphQL merupakan teknologi yang digunakan untuk mengakses data melalui query. Pada praktikum ini, GraphQL digunakan untuk membuat server yang menyediakan data produk dari database SQLite serta client yang dapat mengambil data melalui endpoint server.

### Langkah 3. Membuat virtual environment GraphQL Server

Masuk ke direktori:

```powershell
cd src/graphql/server
```

Buat virtual environment:

```powershell
uv venv
```

Aktifkan virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Jika PowerShell menolak aktivasi karena Execution Policy, jalankan:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kemudian aktifkan kembali:

```powershell
.venv\Scripts\Activate.ps1
```

**Screenshot:**

<img src="Images/03.png" width="700">

**Penjelasan:**

Virtual environment dibuat untuk menyediakan lingkungan Python khusus bagi GraphQL server. Dengan adanya lingkungan virtual, library yang digunakan dapat dikelola secara terpisah dari instalasi Python utama sehingga tidak bercampur dengan project lainnya.

### Langkah 4. Menginstal library GraphQL Server

Buat file `requirements.txt` pada folder `src/graphql/server` dengan isi:

```text
strawberry-graphql
uvicorn
```

Instal library menggunakan perintah:

```powershell
uv pip install -r requirements.txt
```

**Screenshot:**

<img src="Images/04.png" width="700">

**Penjelasan:**

Instalasi dilakukan untuk menyediakan library yang dibutuhkan dalam pembuatan GraphQL server. `strawberry-graphql` digunakan untuk mendefinisikan schema, tipe data, dan query GraphQL. Uvicorn digunakan untuk menjalankan aplikasi GraphQL melalui server ASGI.

### Langkah 5. Menyiapkan database pada folder GraphQL Server

Pastikan file database `departemen-sdm.db` berada di dalam folder:

```text
src/graphql/server/
```

Database tersebut digunakan oleh GraphQL server untuk mengambil data produk.

**Screenshot:**

<img src="Images/05.png" width="700">

**Penjelasan:**

Database diletakkan pada folder server agar program dapat mengakses file SQLite secara langsung. Database yang digunakan tetap berasal dari tugas sebelumnya sehingga data produk yang telah dibuat dapat digunakan kembali dalam praktikum ini.

### Langkah 6. Membuat GraphQL Server

Buat file `graphql_server.py` pada folder `src/graphql/server`.

Isi file dengan kode berikut:

```python
import sqlite3
from pathlib import Path
from typing import List

import strawberry
from strawberry.asgi import GraphQL


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "departemen-sdm.db"


@strawberry.type
class Produk:
    id: int
    kode_produk: str
    nama_produk: str
    tersedia: bool
    harga: float


def get_produk() -> List[Produk]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, kode_produk, nama_produk, tersedia, harga
        FROM produk
        ORDER BY id
        """
    )

    rows = cursor.fetchall()
    conn.close()

    return [
        Produk(
            id=row["id"],
            kode_produk=row["kode_produk"],
            nama_produk=row["nama_produk"],
            tersedia=bool(row["tersedia"]),
            harga=float(row["harga"]),
        )
        for row in rows
    ]


@strawberry.type
class Query:
    @strawberry.field
    def get_produk(self) -> List[Produk]:
        return get_produk()


schema = strawberry.Schema(query=Query)

app = GraphQL(schema)
```

**Screenshot:**

<img src="Images/06.png" width="700">

**Penjelasan:**

GraphQL server dibuat menggunakan library Strawberry. Class `Produk` digunakan untuk mendefinisikan tipe data produk yang akan dikembalikan kepada client. Field yang digunakan terdiri dari ID, kode produk, nama produk, status ketersediaan, dan harga.

Fungsi `get_produk()` digunakan untuk mengakses database SQLite melalui `sqlite3`. Perintah SQL `SELECT` mengambil seluruh data dari tabel produk. Data hasil query kemudian diubah menjadi objek `Produk`.

Class `Query` digunakan untuk mendefinisikan operasi yang dapat diminta oleh client. Field `get_produk` digunakan untuk mengambil seluruh data produk. Schema GraphQL dibuat menggunakan `strawberry.Schema`, sedangkan objek `app` digunakan untuk menjalankan aplikasi GraphQL.

### Langkah 7. Menjalankan GraphQL Server

Jalankan server menggunakan perintah:

```powershell
uv run uvicorn graphql_server:app --reload --port 8000
```

Kemudian buka browser dan akses:

```text
http://localhost:8000/graphql
```

**Screenshot:**

<img src="Images/07.png" width="700">

**Penjelasan:**

Server GraphQL dijalankan menggunakan Uvicorn pada port 8000. Bagian `graphql_server:app` menunjukkan bahwa aplikasi berada pada file `graphql_server.py` dengan objek aplikasi bernama `app`. Parameter `--reload` digunakan agar server melakukan pemuatan ulang secara otomatis ketika source code mengalami perubahan.

Endpoint `/graphql` digunakan untuk mengakses GraphQL Explorer melalui browser.

### Langkah 8. Menguji GraphQL melalui GraphQL Explorer

Pada GraphQL Explorer, masukkan query berikut:

```graphql
query {
  getSdm {
    id
    npp
    nama
  }
}
```

Jalankan query menggunakan tombol Execute atau Play.

**Screenshot:**

<img src="Images/08.png" width="700">

**Penjelasan:**

Query `getProduk` digunakan untuk meminta seluruh data produk dari server. Field yang diminta terdiri dari ID, kode produk, nama produk, status ketersediaan, dan harga.

GraphQL server akan memproses query tersebut, mengambil data dari database SQLite, dan mengembalikan hasil sesuai field yang diminta. Hasil ditampilkan dalam format JSON pada GraphQL Explorer.

## 4.3 GraphQL Client

GraphQL client digunakan untuk mengambil data dari server melalui program Python, selain menggunakan GraphQL Explorer pada browser.

### Langkah 9. Membuat virtual environment GraphQL Client

Masuk ke folder:

```powershell
cd src/graphql/client
```

Buat virtual environment Python 3.14.8:

```powershell
uv venv --python 3.14.8
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instal dependensi:
```powershell
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
```

**Screenshot:**

<img src="Images/09.png" width="700">

**Penjelasan:**

Virtual environment GraphQL Client dibuat secara terpisah dari GraphQL Server agar kebutuhan dependensi client tidak bercampur dengan server. Python 3.14.8 ditentukan secara eksplisit untuk menghindari masalah pemilihan interpreter yang tidak sesuai pada Windows. Selanjutnya, dependensi yang tercantum dalam requirements.txt diinstal ke environment client.

### Langkah 10. Menginstal library GraphQL Client

Buat file `requirements.txt` pada folder `src/graphql/client`:

```text
gql
aiohttp
```

Instal library:

```powershell
uv pip install -r requirements.txt
```

**Screenshot:**

<img src="Images/10.png" width="700">

**Penjelasan:**

Library `gql` digunakan untuk menyusun dan mengirim query GraphQL. `aiohttp` digunakan sebagai transport untuk melakukan komunikasi HTTP secara asynchronous antara client dan server.

### Langkah 11. Membuat GraphQL Client

Buat file `graphql_client.py` pada folder `src/graphql/client`.

Isi file:

```python
import asyncio

from gql import gql, Client
from gql.transport.aiohttp import AIOHTTPTransport


async def main():
    transport = AIOHTTPTransport(
        url="http://localhost:8000/graphql"
    )

    query = gql(
        """
        query {
            getProduk {
                id
                kodeProduk
                namaProduk
                tersedia
                harga
            }
        }
        """
    )

    async with Client(
        transport=transport,
        fetch_schema_from_transport=False,
    ) as session:
        result = await session.execute(query)
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
```

**Screenshot:**

<img src="Images/11.png" width="700">

**Penjelasan:**

Program client dibuat untuk mengakses GraphQL server menggunakan library `gql`. `AIOHTTPTransport` digunakan untuk menentukan alamat endpoint yang akan diakses, yaitu `http://localhost:8000/graphql`.

Query yang dibuat meminta seluruh data produk melalui field `getProduk`. Program kemudian mengirim query menggunakan `session.execute(query)`. Hasil yang diterima dari server disimpan dalam variabel `result` dan ditampilkan pada terminal.

### Langkah 12. Menjalankan GraphQL Client

Pastikan GraphQL server masih berjalan.

Pada terminal client, jalankan:

```powershell
python graphql_client.py
```

**Screenshot:**

<img src="Images/12.png" width="700">

**Penjelasan:**

GraphQL client dijalankan untuk menguji komunikasi dengan server. Client mengirim query kepada endpoint GraphQL, kemudian server mengambil data produk dari database SQLite dan mengembalikan hasil kepada client.

Apabila seluruh data produk berhasil ditampilkan pada terminal, maka komunikasi antara GraphQL client dan server telah berhasil dilakukan.

---

## 4.4 gRPC

gRPC merupakan mekanisme komunikasi client-server menggunakan RPC dan Protocol Buffers. Pada praktikum ini, gRPC digunakan untuk mengambil data produk berdasarkan ID yang dikirimkan oleh client.

### Langkah 13. Membuat virtual environment gRPC Server

Masuk ke folder:

```powershell
cd src/grpc/server
```

Buat virtual environment:

```powershell
uv venv --python 3.14.8
```

Aktifkan:

```powershell
.venv\Scripts\Activate.ps1
```

**Screenshot:**

<img src="Images/13.png" width="700">

**Penjelasan:**

Virtual environment dibuat untuk menyediakan lingkungan Python khusus bagi gRPC server. Lingkungan ini digunakan untuk menjalankan server, mengakses database SQLite, serta menggunakan library gRPC dan file hasil kompilasi Protocol Buffers.

### Langkah 14. Menginstal library gRPC Server

Buat file `requirements.txt` pada folder `src/grpc/server`.

Isi file:

```text
grpcio
grpcio-tools
```

Instal library menggunakan:

```powershell
uv pip install -r requirements.txt
```

**Screenshot:**

<img src="Images/14.png" width="700">

**Penjelasan:**

Library `grpcio` digunakan untuk menjalankan komunikasi gRPC pada server. `grpcio-tools` digunakan untuk melakukan kompilasi file `.proto` menjadi kode Python yang diperlukan dalam implementasi service dan message.

### Langkah 15. Membuat file service.proto

Buat file `service.proto` pada folder `src/grpc/server`.

Isi file:

```proto
syntax = "proto3";

package sdmservice;

message SdmRequest {
    int32 id = 1;
}

message SdmResponse {
    int32 id = 1;
    string npp = 2;
    string nama = 3;
}

service SdmService {
    rpc GetSdm(SdmRequest) returns (SdmResponse);
}
```

**Screenshot:**

<img src="Images/15.png" width="700">

**Penjelasan:**

File `service.proto` digunakan untuk mendefinisikan struktur komunikasi antara gRPC client dan server. Pada file ini terdapat `SdmRequest` yang berisi ID SDM yang akan dicari, serta `SdmResponse` yang berisi ID, NPP, dan nama SDM.

Service `SdmService` memiliki method `GetSdm` yang menerima request berupa ID dan mengembalikan data SDM. File proto ini menjadi kontrak komunikasi yang digunakan oleh client dan server.

### Langkah 16. Mengompilasi service.proto

Pastikan terminal berada di folder:

```text
src/grpc/server
```

Jalankan perintah kompilasi berikut:

```powershell
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
```

Jika kompilasi berhasil, akan terbentuk dua file:

```text
service_pb2.py
service_pb2_grpc.py
```

**Screenshot:**

<img src="Images/16.png" width="700">

**Penjelasan:**

File `service.proto` dikompilasi menggunakan `grpc_tools.protoc` untuk menghasilkan kode Python yang digunakan dalam komunikasi gRPC. File `service_pb2.py` berisi definisi pesan Protocol Buffers, sedangkan `service_pb2_grpc.py` berisi kode service dan stub yang digunakan oleh client maupun server.

File hasil kompilasi tidak perlu diubah secara manual. Jika terdapat perubahan pada definisi proto, perubahan dilakukan pada file `service.proto` dan kemudian dikompilasi ulang.

### Langkah 17. Membuat gRPC Server

Buat file `server.py` pada folder `src/grpc/server`.

Isi file:

```python
from concurrent import futures
import sqlite3

import grpc

import service_pb2
import service_pb2_grpc


class SdmService(service_pb2_grpc.SdmServiceServicer):

    def GetSdm(self, request, context):
        conn = sqlite3.connect("departemen-sdm.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, npp, nama FROM sdm WHERE id = ?",
            (request.id,)
        )

        row = cursor.fetchone()
        conn.close()

        if row is None:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("SDM tidak ditemukan")
            return service_pb2.SdmResponse()

        return service_pb2.SdmResponse(
            id=row[0],
            npp=row[1],
            nama=row[2]
        )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    service_pb2_grpc.add_SdmServiceServicer_to_server(
        SdmService(),
        server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("gRPC Server berjalan pada port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
```

**Screenshot:**

<img src="Images/17.png" width="700">

**Penjelasan:**

gRPC server dibuat dengan mengimplementasikan `SdmService`. Method `GetSdm` menerima request berupa ID SDM dari client dan melakukan pencarian data pada database SQLite, tepatnya pada tabel `sdm`.

Apabila data ditemukan, server mengembalikan data berupa ID, NPP, dan nama dalam bentuk `SdmResponse`. Jika data tidak ditemukan, server mengirimkan status `NOT_FOUND` beserta keterangan SDM tidak ditemukan.

Server dijalankan menggunakan thread pool dan menyediakan layanan komunikasi melalui port 50051.

### Langkah 18. Menjalankan gRPC Server

Pada terminal server yang berada di folder `src/grpc/server`, jalankan:

```powershell
python server.py
```

**Screenshot:**

<img src="Images/18.png" width="700">

**Penjelasan:**

Server gRPC dijalankan untuk menerima request dari client. Jika server berhasil berjalan, terminal menampilkan informasi bahwa server berjalan pada port 50051.

Terminal server harus tetap aktif selama proses pengujian client karena server berfungsi menerima dan memproses request yang dikirimkan oleh client.

### Langkah 19. Membuat virtual environment gRPC Client

Buka terminal baru pada Visual Studio Code, kemudian masuk ke folder:

```powershell
cd "C:\Users\Thinkpad L380\prak-dis-dec\09\src\grpc\client"
```

Buat virtual environment menggunakan Python 3.14.8:

```powershell
uv venv --python 3.14.8
```

Aktifkan virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Screenshot:**

<img src="Images/19.png" width="700">

**Penjelasan:**

Virtual environment dibuat untuk menyediakan lingkungan Python khusus bagi gRPC client. Lingkungan ini digunakan untuk mengelola library yang dibutuhkan dalam menjalankan client dan melakukan komunikasi dengan gRPC server.

### Langkah 20. Menginstal library gRPC Client

Buat file `requirements.txt` pada folder `src/grpc/client`.

Isi file:

```text
grpcio
grpcio-tools
```

Instal library dengan perintah:

```powershell
uv pip install -r requirements.txt
```

Jika perintah `uv pip` mengalami masalah interpreter pada Windows, gunakan alternatif berikut:

```powershell
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
```

**Screenshot:**

<img src="Images/20.png" width="700">

**Penjelasan:**

Library `grpcio` digunakan untuk menjalankan komunikasi gRPC pada client. Sementara itu, `grpcio-tools` digunakan untuk mengompilasi file proto menjadi kode Python yang diperlukan dalam proses komunikasi.

### Langkah 21. Menyalin dan mengompilasi service.proto pada Client

Salin file `service.proto` dari folder server ke folder:

```text
src/grpc/client
```

Pastikan file `service.proto` pada client sama dengan file yang digunakan server.

Pada terminal client, jalankan kompilasi:

```powershell
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
```

Pastikan terbentuk dua file:

```text
service_pb2.py
service_pb2_grpc.py
```

**Screenshot:**

<img src="Images/21.png" width="700">

**Penjelasan:**

File proto pada client harus sama dengan file proto pada server agar struktur request, response, dan service yang digunakan memiliki definisi yang sama. File tersebut dikompilasi untuk menghasilkan kode Python yang diperlukan oleh gRPC client.

### Langkah 22. Membuat gRPC Client

Buat file `client.py` pada folder `src/grpc/client`.

Isi file:

```python
import grpc

import service_pb2
import service_pb2_grpc


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2.SdmServiceStub(channel)

        ids = [1, 10000]

        for sdm_id in ids:
            request = service_pb2.SdmRequest(id=sdm_id)

            try:
                response = stub.GetSdm(request)

                print(f"Data SDM dengan ID {sdm_id}:")
                print("ID:", response.id)
                print("NPP:", response.npp)
                print("Nama:", response.nama)

            except grpc.RpcError as error:
                print(f"Request SDM ID {sdm_id} gagal")
                print("Status:", error.code())
                print("Keterangan:", error.details())

            print("-" * 30)


if __name__ == "__main__":
    run()
```

**Screenshot:**

<img src="Images/22.png" width="700">

**Penjelasan:**

gRPC client dibuat untuk mengakses layanan yang disediakan oleh server. Client menggunakan `grpc.insecure_channel` untuk membuat koneksi ke server melalui alamat `localhost:50051`.

Stub `SdmServiceStub` digunakan untuk memanggil method `GetSdm`. Client mengirim dua request, yaitu ID 1 dan ID 10000. ID 1 digunakan untuk menguji data yang tersedia, sedangkan ID 10000 digunakan untuk menguji data yang tidak tersedia.

Jika request berhasil, client menampilkan ID, NPP, dan nama SDM. Jika request gagal, client menampilkan status dan keterangan error yang diterima dari server.

### Langkah 23. Menjalankan gRPC Client

Pastikan gRPC server pada terminal server masih berjalan.

Pada terminal client, jalankan:

```powershell
python client.py
```

**Screenshot:**

<img src="Images/23.png" width="700">

**Penjelasan:**

Program client dijalankan untuk menguji komunikasi antara client dan server. Client mengirimkan dua request kepada server, yaitu request dengan ID 1 dan ID 10000.

Request dengan ID 1 digunakan untuk mengambil data SDM yang tersedia pada database. Request dengan ID 10000 digunakan untuk menguji penanganan ketika data tidak ditemukan.

Apabila data SDM dengan ID 1 berhasil ditampilkan dan request ID 10000 menghasilkan error `NOT_FOUND`, maka proses komunikasi gRPC serta penanganan data yang tidak ditemukan berhasil diuji.


---

# 5. 🔴 TUGAS PRAKTIKUM

> **Bagian ini merupakan pengerjaan langsung dari dua tugas yang terdapat pada halaman terakhir modul.**

## 5.1 🔴 TUGAS 1 — GRAPHQL

**Instruksi tugas:**

Dengan menggunakan file SQLite pada tugas kemarin, yaitu tabel yang mempunyai satu primary key dan setidaknya berisi data dengan tipe INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT, buat GraphQL endpoint untuk tabel tersebut dan berikan contoh akses client untuk mengambil semua data.

### Langkah 24. Membuat GraphQL endpoint untuk tabel produk

GraphQL endpoint dibuat menggunakan database SQLite `departemen-sdm.db` yang telah digunakan pada tugas sebelumnya. Tabel yang digunakan adalah `produk`, dengan field `id`, `kode_produk`, `nama_produk`, `tersedia`, dan `harga`.

File yang digunakan:

```text
src/graphql/server/graphql_server.py
```

Source code GraphQL server:

```python
import sqlite3
from pathlib import Path
from typing import List

import strawberry
from strawberry.asgi import GraphQL


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "departemen-sdm.db"


@strawberry.type
class Produk:
    id: int
    kode_produk: str
    nama_produk: str
    tersedia: bool
    harga: float


def get_produk() -> List[Produk]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, kode_produk, nama_produk, tersedia, harga
        FROM produk
        ORDER BY id
        """
    )

    rows = cursor.fetchall()
    conn.close()

    return [
        Produk(
            id=row["id"],
            kode_produk=row["kode_produk"],
            nama_produk=row["nama_produk"],
            tersedia=bool(row["tersedia"]),
            harga=float(row["harga"]),
        )
        for row in rows
    ]


@strawberry.type
class Query:
    @strawberry.field
    def get_produk(self) -> List[Produk]:
        return get_produk()


schema = strawberry.Schema(query=Query)

app = GraphQL(schema)
```

**Screenshot TUGAS 1 — GraphQL Endpoint**

<img src="Images/24.png" width="700">

**Penjelasan:**

GraphQL endpoint dibuat menggunakan Strawberry dengan mendefinisikan tipe data `Produk` yang sesuai dengan struktur tabel SQLite. Fungsi `get_produk()` digunakan untuk mengambil seluruh data produk melalui perintah SQL `SELECT`.

Field `get_produk` pada class `Query` digunakan sebagai operasi query yang dapat dipanggil oleh client. Schema GraphQL kemudian dibuat dan aplikasi dijalankan menggunakan objek `app`.

Endpoint ini memungkinkan client mengakses seluruh data produk melalui query GraphQL.

### Langkah 25. Menjalankan dan menguji GraphQL endpoint

Jalankan GraphQL server pada folder `src/graphql/server`:

```powershell
uv run uvicorn graphql_server:app --reload --port 8000
```

Kemudian buka browser:

```text
http://localhost:8000/graphql
```

Masukkan query:

```graphql
query {
  getSdm {
    id
    npp
    nama
  }
}
```

Jalankan query menggunakan tombol Execute.

**Screenshot TUGAS 1 — Hasil GraphQL Query**

<img src="Images/25.png" width="700">

**Penjelasan:**

Pengujian dilakukan dengan mengirimkan query `getProduk` melalui GraphQL Explorer. Query tersebut meminta seluruh data produk beserta field ID, kode produk, nama produk, status ketersediaan, dan harga.

Server mengambil data dari SQLite kemudian mengembalikannya dalam format JSON sesuai field yang diminta. Apabila seluruh data produk berhasil ditampilkan, GraphQL endpoint telah berhasil dibuat dan dapat digunakan untuk mengambil semua data dari tabel.

### Langkah 26. Membuat contoh GraphQL Client untuk mengambil seluruh data

File client yang digunakan:

```text
src/graphql/client/graphql_client.py
```

Source code:

```python
import asyncio

from gql import gql, Client
from gql.transport.aiohttp import AIOHTTPTransport


async def main():
    transport = AIOHTTPTransport(
        url="http://localhost:8000/graphql"
    )

    query = gql(
        """
        query {
            getProduk {
                id
                kodeProduk
                namaProduk
                tersedia
                harga
            }
        }
        """
    )

    async with Client(
        transport=transport,
        fetch_schema_from_transport=False,
    ) as session:
        result = await session.execute(query)
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
```

**Screenshot TUGAS 1 — GraphQL Client**

<img src="Images/26.png" width="700">

**Penjelasan:**

GraphQL client dibuat menggunakan library `gql` dan `AIOHTTPTransport`. Client terhubung ke endpoint GraphQL yang berjalan pada port 8000.

Query `getProduk` digunakan untuk mengambil seluruh data produk. Program mengirim query menggunakan `session.execute(query)` dan menampilkan hasilnya melalui terminal. Dengan adanya client ini, pengambilan seluruh data tidak hanya dapat dilakukan melalui browser, tetapi juga melalui program Python.

### Langkah 27. Menjalankan GraphQL Client

Pastikan server GraphQL masih aktif pada terminal server.

Jalankan client:

```powershell
python graphql_client.py
```

**Screenshot TUGAS 1 — Output Client**

<img src="Images/27.png" width="700">

**Penjelasan:**

Program client dijalankan untuk mengirim request kepada GraphQL server. Server mengambil seluruh data produk dari database SQLite kemudian mengembalikan hasil query kepada client.

Apabila seluruh data produk berhasil ditampilkan pada terminal, maka tugas pembuatan GraphQL endpoint dan contoh client untuk mengambil semua data telah selesai dikerjakan.

---

## 5.2 🔴 TUGAS 2 — gRPC

**Instruksi tugas:**

Dengan menggunakan file SQLite pada tugas kemarin, yaitu tabel yang mempunyai satu primary key dan setidaknya berisi data dengan tipe INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT, buat `service.proto` untuk semua data tersebut, lakukan kompilasi, buat gRPC server, dan berikan contoh gRPC client untuk mengambil salah satu data.

### Langkah 28. Membuat file service.proto untuk seluruh field produk

Buat file:

```text
src/grpc/server/service.proto
```

Isi file dengan kode berikut:

```proto
syntax = "proto3";

package produkservice;

message ProdukRequest {
    int32 id = 1;
}

message ProdukResponse {
    int32 id = 1;
    string kode_produk = 2;
    string nama_produk = 3;
    bool tersedia = 4;
    float harga = 5;
}

service ProdukService {
    rpc GetProduk(ProdukRequest) returns (ProdukResponse);
}
```

**Screenshot TUGAS 2 — service.proto**

<img src="Images/28.png" width="700">

**Penjelasan:**

File `service.proto` dibuat untuk mendefinisikan struktur pesan dan service gRPC berdasarkan seluruh field yang terdapat pada tabel produk.

`ProdukRequest` digunakan untuk mengirimkan ID produk yang ingin diambil. `ProdukResponse` memuat seluruh field produk, yaitu ID, kode produk, nama produk, status ketersediaan, dan harga.

Service `ProdukService` menyediakan method `GetProduk` yang menerima request dan mengembalikan response berupa data produk. Definisi ini digunakan oleh server dan client agar keduanya memiliki struktur komunikasi yang sama.

### Langkah 29. Mengompilasi service.proto

Pastikan file `service.proto` berada pada folder server gRPC.

Jalankan perintah:

```powershell
uv run python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
```

Hasil kompilasi menghasilkan dua file:

```text
service_pb2.py
service_pb2_grpc.py
```

**Screenshot TUGAS 2 — Hasil Kompilasi**

<img src="Images/29.png" width="700">

**Penjelasan:**

Kompilasi dilakukan untuk menghasilkan kode Python berdasarkan definisi pada file `service.proto`. File `service_pb2.py` berisi struktur pesan Protocol Buffers, sedangkan `service_pb2_grpc.py` berisi kode service, stub, dan fungsi pendukung komunikasi gRPC.

File hasil kompilasi digunakan dalam implementasi server dan client. Apabila terdapat perubahan pada file proto, file hasil kompilasi harus dibuat ulang.

### Langkah 30. Membuat gRPC Server untuk mengakses data produk

Buat file:

```text
src/grpc/server/server.py
```

Isi file:

```python
from concurrent import futures
from pathlib import Path
import sqlite3

import grpc

import service_pb2
import service_pb2_grpc


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "departemen-sdm.db"


class ProdukService(service_pb2_grpc.ProdukServiceServicer):

    def GetProduk(self, request, context):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, kode_produk, nama_produk, tersedia, harga
            FROM produk
            WHERE id = ?
            """,
            (request.id,),
        )

        row = cursor.fetchone()
        conn.close()

        if row is None:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Produk tidak ditemukan")
            return service_pb2.ProdukResponse()

        return service_pb2.ProdukResponse(
            id=row["id"],
            kode_produk=row["kode_produk"],
            nama_produk=row["nama_produk"],
            tersedia=bool(row["tersedia"]),
            harga=float(row["harga"]),
        )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    service_pb2_grpc.add_ProdukServiceServicer_to_server(
        ProdukService(),
        server,
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("gRPC Server berjalan pada port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
```

**Screenshot TUGAS 2 — Source code gRPC Server**

<img src="Images/30.png" width="700">

**Penjelasan:**

gRPC server dibuat dengan mengimplementasikan service `ProdukService`. Method `GetProduk` menerima request berisi ID produk yang dikirimkan oleh client.

Server melakukan pencarian pada database SQLite menggunakan perintah SQL `SELECT` dengan kondisi `WHERE id = ?`. Jika data ditemukan, seluruh field produk dikembalikan melalui `ProdukResponse`.

Apabila data tidak ditemukan, server mengirim status `NOT_FOUND` dan keterangan error. Server menggunakan thread pool untuk menangani request dan menyediakan layanan melalui port 50051.

### Langkah 31. Menjalankan gRPC Server

Jalankan perintah berikut pada folder server:

```powershell
uv run python server.py
```

**Screenshot TUGAS 2 — gRPC Server berjalan**

<img src="Images/31.png" width="700">

**Penjelasan:**

Server dijalankan untuk menyediakan layanan gRPC yang dapat diakses oleh client. Setelah berhasil dijalankan, server menunggu request pada port 50051.

Terminal server harus tetap aktif selama client melakukan request agar proses komunikasi dapat berlangsung.

### Langkah 32. Membuat gRPC Client untuk mengambil salah satu data

Buat file:

```text
src/grpc/client/client.py
```

Isi file:

```python
import grpc

import service_pb2
import service_pb2_grpc


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.SdmServiceStub(channel)

        ids = [1, 10000]

        for sdm_id in ids:
            request = service_pb2.SdmRequest(id=sdm_id)

            try:
                response = stub.GetSdm(request)

                print("Data SDM berhasil diperoleh:")
                print("ID:", response.id)
                print("NPP:", response.npp)
                print("Nama:", response.nama)

            except grpc.RpcError as error:
                print("Request SDM gagal")
                print("Status:", error.code())
                print("Keterangan:", error.details())

            print("-" * 30)


if __name__ == "__main__":
    run()
```

**Screenshot TUGAS 2 — Source code gRPC Client**

<img src="Images/32.png" width="700">

**Penjelasan:**

gRPC client dibuat untuk mengakses layanan yang disediakan oleh server. Client menggunakan `insecure_channel` untuk membangun koneksi ke server pada alamat `localhost:50051`.

Stub `ProdukServiceStub` digunakan untuk memanggil method `GetProduk`. Request dikirim dengan ID produk bernilai 1. Server akan mencari data tersebut pada database dan mengembalikan response apabila data ditemukan.

Penanganan error dilakukan menggunakan `grpc.RpcError` agar client dapat menampilkan status serta keterangan apabila request gagal.

### Langkah 33. Menyalin dan mengompilasi file proto pada Client

Salin file `service.proto` dari folder server ke folder client:

```text
src/grpc/client/
```

Kemudian jalankan perintah berikut pada folder client:

```powershell
uv run python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
```

Pastikan file berikut terbentuk:

```text
service_pb2.py
service_pb2_grpc.py
```

**Screenshot TUGAS 2 — File proto dan hasil kompilasi pada Client**

<img src="Images/33.png" width="700">

**Penjelasan:**

File proto disalin ke folder client agar client menggunakan definisi pesan dan service yang sama dengan server. File tersebut dikompilasi menjadi kode Python yang digunakan untuk membuat request dan memanggil method gRPC.

Kompilasi pada sisi client diperlukan karena client menggunakan modul hasil kompilasi untuk membentuk pesan request dan menggunakan stub yang sesuai dengan service server.

### Langkah 34. Menjalankan gRPC Client untuk mengambil data yang tersedia

Pastikan gRPC server masih berjalan.

Pada terminal client, jalankan:

```powershell
python client.py
```

**Screenshot TUGAS 2 — Hasil gRPC Client untuk ID yang tersedia**

<img src="Images/34.png" width="700">

**Penjelasan:**

Client mengirim request untuk mengambil data produk dengan ID 1. Server menerima request tersebut dan melakukan pencarian data pada database SQLite.

Jika data ditemukan, server mengembalikan informasi produk yang terdiri dari ID, kode produk, nama produk, status ketersediaan, dan harga. Data tersebut kemudian ditampilkan oleh client pada terminal.

Pengujian ini menunjukkan bahwa gRPC client dapat mengambil salah satu data dari database melalui method `GetProduk`.

### Langkah 35. Menguji gRPC Client dengan ID yang tidak tersedia

Ubah request pada file `client.py` menjadi:

```python
rrequest = service_pb2.SdmRequest(id=sdm_id)
```

Simpan file, kemudian jalankan kembali:

```powershell
uv run python client.py
```

**Screenshot TUGAS 2 — Hasil gRPC Client untuk ID tidak ditemukan**

<img src="Images/35.png" width="700">

**Penjelasan:**

Pengujian dilakukan dengan mengirimkan ID produk 10000 yang tidak tersedia pada database. Server akan melakukan pencarian berdasarkan ID tersebut. Apabila data tidak ditemukan, server mengembalikan status `NOT_FOUND` dan keterangan `Produk tidak ditemukan`.

Client kemudian menangkap error menggunakan `grpc.RpcError` dan menampilkan informasi status serta keterangan error pada terminal.

Pengujian ini dilakukan untuk mengetahui bagaimana gRPC menangani request yang tidak memiliki data sesuai ID yang diminta.

---

# 6. ANALISIS HASIL PRAKTIKUM

Pada praktikum Modul 9 dilakukan penerapan komunikasi client-server menggunakan GraphQL dan gRPC dengan database SQLite sebagai sumber data. Kedua teknologi tersebut digunakan untuk mengakses data produk, tetapi memiliki mekanisme komunikasi yang berbeda.

Pada GraphQL, dibuat server yang memiliki schema, tipe data, dan query untuk mengambil seluruh data produk dari database. Client mengirim query melalui endpoint GraphQL dan menentukan field yang ingin diambil. Server kemudian memproses query, mengambil data dari SQLite, dan mengembalikan hasil kepada client. Pengujian GraphQL dilakukan melalui GraphQL Explorer dan program client menggunakan library `gql`.

Pada gRPC, komunikasi dilakukan menggunakan definisi pesan dan service pada file `service.proto`. File tersebut dikompilasi menjadi kode Python yang digunakan oleh server dan client. Client mengirim request berdasarkan ID produk, kemudian server mengambil data dari database dan mengembalikan response. Selain pengambilan data, dilakukan juga pengujian terhadap ID yang tidak ditemukan untuk melihat penanganan error pada server.

GraphQL memiliki kelebihan dalam fleksibilitas pengambilan data karena client dapat menentukan field yang dibutuhkan melalui query. Sementara itu, gRPC menggunakan struktur request dan response yang telah ditentukan sehingga komunikasi dilakukan melalui method service yang terstruktur.

Melalui kedua implementasi tersebut, dapat diketahui bahwa GraphQL dan gRPC dapat digunakan sebagai alternatif komunikasi antar layanan pada arsitektur microservices. Pemilihan teknologi dapat disesuaikan dengan kebutuhan aplikasi, jenis data, serta mekanisme komunikasi yang diperlukan.

# 7. KESIMPULAN

Berdasarkan praktikum Modul 9 tentang Arsitektur Microservices untuk Sistem Terdistribusi: GraphQL dan gRPC, dapat disimpulkan bahwa GraphQL dan gRPC merupakan teknologi yang dapat digunakan untuk mendukung komunikasi antara client dan server dalam sistem terdistribusi.

GraphQL memungkinkan client mengambil data melalui query dengan menentukan field yang dibutuhkan. Pembuatan GraphQL server menggunakan Strawberry dan client menggunakan library `gql` memberikan pemahaman mengenai proses permintaan serta pengembalian data melalui endpoint GraphQL.

gRPC memungkinkan komunikasi client dan server melalui method yang didefinisikan menggunakan Protocol Buffers. Pembuatan file `service.proto`, proses kompilasi, implementasi server, dan client menunjukkan bagaimana request serta response digunakan dalam komunikasi gRPC.

Melalui praktikum ini, diperoleh pemahaman mengenai perbedaan mekanisme GraphQL dan gRPC serta penerapannya dalam mengakses database SQLite. Kedua teknologi tersebut dapat digunakan dalam pengembangan sistem terdistribusi sesuai kebutuhan aplikasi.

# 8. REFERENSI

1. Modul 9 Praktikum Sistem Terdistribusi dan Terdesentralisasi, Universitas Teknologi Digital Indonesia.
2. Dokumentasi Strawberry GraphQL: https://strawberry.rocks/
3. Dokumentasi gql Python: https://github.com/graphql-python/gql
4. Dokumentasi gRPC: https://grpc.io/docs/
5. Dokumentasi Protocol Buffers: https://protobuf.dev/
6. Dokumentasi SQLite: https://sqlite.org/docs.html
7. Dokumentasi uv: https://docs.astral.sh/uv/
