from tabulate import tabulate

def normalisasiPlat(teks):
    return " ".join(teks.strip().upper().split())

def formatNamaMotor(teks):
    if teks.islower():
        return teks.title()
    return teks

def tampilkanTabel(dataMotor):
    rows = []
    for platNomor, motor in dataMotor.items():
        rows.append([
            platNomor,
            motor["namaMotor"],
            motor["jenisTransmisi"],
            f"Rp{motor["hargaSewaHarian"]:,}",
            motor["statusKetersediaan"],
        ])
    headers = [
        "Plat Nomor",
        "nama Motor",
        "jenis Transmisi",
        "harga Sewa Harian",
        "status Ketersediaan",
    ]
    print(tabulate(rows, headers=headers, tablefmt="simple_grid"))

def inputTeks(pesan):
    while True:
        nilai = input(pesan).strip()
        if nilai != "":
            return nilai
        print("Input tidak boleh kosong. Silakan coba lagi.")

def inputPlat(pesan):
    return normalisasiPlat(inputTeks(pesan))

def inputAngka(pesan, minimal=0):
    while True:
        nilai = input(pesan).strip()
        if nilai.isdigit():
            angka = int(nilai)
            if angka >= minimal:
                return angka
            print(f"Input harus berupa angka minimal {minimal}.")
        else:
            print("Input tidak valid. Harap masukkan angka bulat.")

def inputYaTidak(pesan):
    while True:
        jawaban = input(pesan).strip().lower()
        if jawaban == "ya":
            return True
        if jawaban == "tidak":
            return False
        print("Pilihan tidak valid. Harap masukkan 'ya' atau 'tidak'.")

def inputPilihan(pesan, daftarPilihan):
    while True:
        print(pesan)
        for index, opsi in enumerate(daftarPilihan, start=1):
            print(f"  {index}. {opsi}")
        jawaban = input("Masukkan nomor atau nama pilihan = ").strip()

        if jawaban.isdigit():
            nomor = int(jawaban)
            if 1 <= nomor <= len(daftarPilihan):
                return daftarPilihan[nomor - 1]

        for opsi in daftarPilihan:
            if jawaban.lower() == opsi.lower():
                return opsi

        print("Pilihan tidak valid. Silakan pilih sesuai daftar di atas.")

def menuRead(daftarMotor):
    pilihanTransmisi = ["Matic", "Bebek", "Kopling"]
    pilihanLokasiPlat = ["B", "D", "F"]

    while True:
        print()
        print("========== MENU TAMPILKAN DATA MOTOR =========")
        print("1. Tampilkan Seluruh Data Motor")
        print("2. Tampilkan Data Motor Berdasarkan Plat Nomor")
        print("3. Tampilkan Data Motor Berdasarkan Jenis Transmisi")
        print("4. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (1-4) = ").strip()
        print()

        if pilihan == "1":
            if not daftarMotor:
                print("Data tidak ada.")
            else:
                print("============= Daftar Motor Lengkap ============")
                tampilkanTabel(daftarMotor)

        elif pilihan == "2":
            if not daftarMotor:
                print("Data tidak ada.")
            else:
                lokasiPlat = inputPilihan(
                    "Pilih Lokasi Plat Nomor:",
                    pilihanLokasiPlat,
                )
                filterMotor = {
                    plat: motor
                    for plat, motor in daftarMotor.items()
                    if plat.split()[0].upper() == lokasiPlat
                }
                if filterMotor:
                    print(
                        f"\n========== Data Motor dengan Plat Nomor {lokasiPlat} =========="
                    )
                    tampilkanTabel(filterMotor)
                else:
                    print(
                        f"Tidak ada data motor dengan plat nomor {lokasiPlat}."
                    )

        elif pilihan == "3":
            if not daftarMotor:
                print("Data tidak ada.")
            else:
                jenisTransmisi = inputPilihan("Pilih Jenis Transmisi:", pilihanTransmisi)
                filterMotor = {
                    plat: motor
                    for plat, motor in daftarMotor.items()
                    if motor["jenisTransmisi"].lower() == jenisTransmisi.lower()
                }
                if filterMotor:
                    print(f"\n========== Data Motor Transmisi {jenisTransmisi} ==========")
                    tampilkanTabel(filterMotor)
                else:
                    print(f"Tidak ada data motor dengan jenis transmisi {jenisTransmisi}.")

        elif pilihan == "4":
            break

        else:
            print("Pilihan yang Anda masukkan tidak valid.")

def menuCreate(daftarMotor):
    pilihanTransmisi = ["Matic", "Bebek", "Kopling"]
    pilihanStatus = ["Tersedia", "Disewa", "Perawatan"]

    while True:
        print()
        print("=========== MENU TAMBAH DATA MOTOR ===========")
        print("1. Tambah Data Motor Baru")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (1-2) = ").strip()
        print()

        if pilihan == "1":
            plat = inputPlat("Masukkan Plat Nomor Baru (contoh: B 4512 TYZ) = ")
            if plat in daftarMotor:
                print("Data sudah ada! Plat nomor tersebut sudah terdaftar.")
                continue

            namaMotor = formatNamaMotor(
                inputTeks("Masukkan Nama Motor (contoh: Honda Vario 160) = ")
            )
            jenisTransmisi = inputPilihan("Pilih Jenis Transmisi:", pilihanTransmisi)
            hargaSewa = inputAngka("Masukkan Harga Sewa per Hari = Rp", minimal=1)
            status = inputPilihan("Pilih Status Ketersediaan:", pilihanStatus)

            dataBaru = {
                "namaMotor": namaMotor,
                "jenisTransmisi": jenisTransmisi,
                "hargaSewaHarian": hargaSewa,
                "statusKetersediaan": status,
            }

            print("\nPreview data motor yang akan ditambahkan:")
            tampilkanTabel({plat: dataBaru})

            if inputYaTidak("Apakah Anda ingin menyimpan data ini? (ya/tidak) = "):
                daftarMotor[plat] = dataBaru
                print("Data berhasil disimpan.")
            else:
                print("Penambahan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan yang Anda masukkan tidak valid.")

def menuUpdate(daftarMotor, daftarSewa):
    kolomMap = {
        "namaMotor": "namaMotor",
        "jenisTransmisi": "jenisTransmisi",
        "hargaSewaHarian": "hargaSewaHarian",
        "statusKetersediaan": "statusKetersediaan",
    }
    pilihanTransmisi = ["Matic", "Bebek", "Kopling"]
    pilihanStatus = ["Tersedia", "Disewa", "Perawatan"]

    while True:
        print()
        print("============ MENU UBAH DATA MOTOR ============")
        print("1. Ubah Data Motor")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (1-2) = ").strip()
        print()

        if pilihan == "1":
            if not daftarMotor:
                print("Data yang Anda cari tidak ada (daftar motor kosong).")
                continue

            tampilkanTabel(daftarMotor)
            plat = inputPlat("Masukkan Plat Nomor Motor yang Ingin Diubah = ")

            if plat not in daftarMotor:
                print("Data yang Anda cari tidak ada.")
                continue

            print(f"\nData saat ini untuk {plat}:")
            tampilkanTabel({plat: daftarMotor[plat]})

            if not inputYaTidak("Apakah Anda ingin melanjutkan update data ini? (ya/tidak) = "):
                print("Update data dibatalkan.")
                continue

            while True:
                inputKolom = inputTeks(
                    "Masukkan nama kolom yang ingin diubah "
                    "(namaMotor/jenisTransmisi/hargaSewaHarian/statusKetersediaan) = "
                ).strip().lower().replace(" ", "_")

                kolomMapInput = {kolom.lower(): kolom for kolom in kolomMap}
                if inputKolom == "platnomor":
                    print("Kolom 'platNomor' adalah Primary Key (unik) dan tidak dapat diubah.")
                elif inputKolom in kolomMapInput:
                    kolomDipilih = kolomMapInput[inputKolom]
                    break
                else:
                    print(
                        "Nama kolom tidak valid. Pilih: namaMotor, jenisTransmisi, "
                        "hargaSewaHarian, atau statusKetersediaan."
                    )

            nilaiLama = daftarMotor[plat][kolomDipilih]
            if kolomDipilih == "hargaSewaHarian":
                nilaiBaru = inputAngka("Masukkan hargaSewaHarian baru = Rp", minimal=1)
                tampilLama = f"Rp{nilaiLama:,}"
                tampilBaru = f"Rp{nilaiBaru:,}"
            elif kolomDipilih == "jenisTransmisi":
                nilaiBaru = inputPilihan("Pilih jenisTransmisi baru:", pilihanTransmisi)
                tampilLama = nilaiLama
                tampilBaru = nilaiBaru
            elif kolomDipilih == "statusKetersediaan":
                nilaiBaru = inputPilihan("Pilih statusKetersediaan baru:", pilihanStatus)
                tampilLama = nilaiLama
                tampilBaru = nilaiBaru
            else:
                nilaiBaru = formatNamaMotor(inputTeks("Masukkan namaMotor baru = "))
                tampilLama = nilaiLama
                tampilBaru = nilaiBaru

            print(
                f"\nRencana perubahan pada {plat}: {kolomDipilih} "
                f"dari '{tampilLama}' menjadi '{tampilBaru}'"
            )
            if inputYaTidak("Apakah Anda yakin ingin mengupdate data ini? (ya/tidak) = "):
                daftarMotor[plat][kolomDipilih] = nilaiBaru
                if kolomDipilih == "statusKetersediaan" and nilaiBaru != "Disewa":
                    if plat in daftarSewa:
                        del daftarSewa[plat]
                print("Data berhasil diupdate.")
            else:
                print("Update data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan yang Anda masukkan tidak valid.")

def menuDelete(daftarMotor, daftarSewa):
    while True:
        print()
        print("============ MENU HAPUS DATA MOTOR ===========")
        print("1. Hapus Data Motor")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu (1-2) = ").strip()
        print()

        if pilihan == "1":
            if not daftarMotor:
                print("Data yang Anda cari tidak ada (daftar motor kosong).")
                continue

            tampilkanTabel(daftarMotor)
            plat = inputPlat("Masukkan Plat Nomor Motor yang Ingin Dihapus = ")

            if plat not in daftarMotor:
                print("Data yang Anda cari tidak ada.")
                continue

            print(f"\nData yang akan dihapus ({plat}):")
            tampilkanTabel({plat: daftarMotor[plat]})

            if daftarMotor[plat]["statusKetersediaan"] == "Disewa":
                print("Perhatian: Motor ini saat ini sedang berstatus 'Disewa'.")

            if inputYaTidak("Apakah Anda yakin ingin menghapus data ini? (ya/tidak) = "):
                del daftarMotor[plat]
                if plat in daftarSewa:
                    del daftarSewa[plat]
                print("Data berhasil dihapus.")
            else:
                print("Penghapusan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan yang Anda masukkan tidak valid.")

def tampilkanCart(cart, total):
    print("\n==================== Isi Cart Sewa ====================")
    rows = []
    for item in cart:
        rows.append([
            item["platNomor"],
            item["namaMotor"],
            item["jenisTransmisi"],
            f"Rp{item['hargaSewaHarian']:,}",
            f"{item['lamaSewa']} Hari",
            f"Rp{item['subtotal']:,}",
        ])
    headers = [
        "Plat Nomor",
        "nama Motor",
        "jenis Transmisi",
        "Harga/Hari",
        "Lama Sewa",
        "Subtotal",
    ]
    print(tabulate(rows, headers=headers, tablefmt="simple_grid"))
    print(f"Total Biaya Sewa = Rp{total:,}")
    print("=" * 55)

def prosesSewa(daftarMotor, daftarSewa):
    cart = []

    while True:
        platDiCart = []
        for item in cart:
            platDiCart.append(item["platNomor"])

        sisaTersedia = {}
        for plat, motor in daftarMotor.items():
            if motor["statusKetersediaan"] == "Tersedia" and plat not in platDiCart:
                sisaTersedia[plat] = motor

        if not sisaTersedia:
            if not cart:
                print("Maaf, saat ini belum ada motor yang Tersedia.")
                return False
            print("Semua motor yang tersedia sudah dimasukkan ke dalam cart.")
            break

        print("\n=========== Motor Tersedia untuk Disewa ===========")
        tampilkanTabel(sisaTersedia)

        platBeli = inputPlat(
            "Masukkan Plat Nomor Motor yang Ingin Disewa (ketik BATAL bila selesai/kembali) = "
        )
        if platBeli == "BATAL":
            break

        if platBeli not in daftarMotor:
            print("Plat nomor tidak ditemukan. Masukkan plat nomor yang terdaftar.")
            continue

        motorDipilih = daftarMotor[platBeli]
        if motorDipilih["statusKetersediaan"] != "Tersedia":
            print(
                f"Motor {motorDipilih['namaMotor']} tidak bisa disewa karena berstatus "
                f"'{motorDipilih['statusKetersediaan']}'."
            )
            continue

        if platBeli in platDiCart:
            print("Motor tersebut sudah ada di cart Anda.")
            continue

        lamaSewa = inputAngka(
            f"Masukkan lama sewa {motorDipilih['namaMotor']} (dalam hari) = ",
            minimal=1,
        )
        subtotal = lamaSewa * motorDipilih["hargaSewaHarian"]

        cart.append({
            "platNomor": platBeli,
            "namaMotor": motorDipilih["namaMotor"],
            "jenisTransmisi": motorDipilih["jenisTransmisi"],
            "hargaSewaHarian": motorDipilih["hargaSewaHarian"],
            "lamaSewa": lamaSewa,
            "subtotal": subtotal,
        })

        total = 0
        for item in cart:
            total += item["subtotal"]

        tampilkanCart(cart, total)

        if not inputYaTidak("Mau sewa motor yang lain? (ya/tidak) = "):
            break

    if not cart:
        print("Belum ada motor yang disewa. Kembali ke menu transaksi.")
        return False

    namaPenyewa = inputTeks("Masukkan Nama Penyewa = ").title()

    total = 0
    for item in cart:
        total += item["subtotal"]

    print(f"\nPenyewa: {namaPenyewa}")
    print(f"Total Yang Harus Dibayar = Rp{total:,}")

    while True:
        uangBayar = inputAngka("Masukkan Jumlah Uang = Rp", minimal=0)
        if uangBayar >= total:
            print(f"\nTerima Kasih, {namaPenyewa}! Sewa motor berhasil diproses.")
            print(f"Uang Kembali Anda = Rp{uangBayar - total:,}")
            for item in cart:
                plat = item["platNomor"]
                daftarMotor[plat]["statusKetersediaan"] = "Disewa"
                daftarSewa[plat] = {
                    "namaPenyewa": namaPenyewa,
                    "namaMotor": item["namaMotor"],
                    "lamaSewa": item["lamaSewa"],
                    "totalBiaya": item["subtotal"],
                }

            return inputYaTidak("Apakah Anda ingin keluar dari aplikasi Rental Motor? (ya/tidak) = ")

        print(f"Nominal belum mencukupi. Kurang sebesar Rp{total - uangBayar:,}.")
        if not inputYaTidak("Apakah Anda ingin mencoba bayar lagi? (ya/tidak) = "):
            print("Transaksi dibatalkan. Status motor tidak berubah.")
            return False

def prosesPengembalian(daftarMotor, daftarSewa):
    motorDisewa = {}
    for plat, motor in daftarMotor.items():
        if motor["statusKetersediaan"] == "Disewa":
            motorDisewa[plat] = motor

    if not motorDisewa:
        print("Saat ini tidak ada motor yang sedang disewa.")
        return

    print("=========== Daftar Motor Sedang Disewa ===========")
    tampilkanTabel(motorDisewa)

    plat = inputPlat(
        "Masukkan Plat Nomor Motor yang Dikembalikan (atau ketik BATAL) = "
    )
    if plat == "BATAL":
        return

    if plat not in daftarMotor:
        print("Plat nomor tidak ditemukan.")
        return

    if daftarMotor[plat]["statusKetersediaan"] != "Disewa":
        print(
            f"Motor {plat} tidak sedang disewa (status saat ini: "
            f"'{daftarMotor[plat]['statusKetersediaan']}')."
        )
        return

    if plat in daftarSewa:
        info = daftarSewa[plat]
        print(
            f"\nInfo Sewa: Penyewa '{info['namaPenyewa']}', "
            f"Lama Sewa {info['lamaSewa']} Hari, Total Rp{info['totalBiaya']:,}"
        )

    if inputYaTidak(
        f"Konfirmasi pengembalian motor {plat} ({daftarMotor[plat]['namaMotor']})? (ya/tidak) = "
    ):
        daftarMotor[plat]["statusKetersediaan"] = "Tersedia"
        if plat in daftarSewa:
            del daftarSewa[plat]
        print("Pengembalian berhasil. Status motor kini 'Tersedia'.")
    else:
        print("Pengembalian dibatalkan.")


def tampilkanDaftarSewa(daftarMotor, daftarSewa):
    rows = []
    for plat, motor in daftarMotor.items():
        if motor["statusKetersediaan"] == "Disewa":
            if plat in daftarSewa:
                info = daftarSewa[plat]
                rows.append([
                    plat,
                    motor["namaMotor"],
                    info["namaPenyewa"],
                    f"{info['lamaSewa']} Hari",
                    f"Rp{info['totalBiaya']:,}",
                ])
            else:
                rows.append([
                    plat,
                    motor["Nama Motor"],
                    "Belum tercatat",
                    "-",
                    "-",
                ])

    if not rows:
        print("Saat ini tidak ada motor yang sedang disewa.")
        return

    headers = ["Plat Nomor", "Nama Motor", "Nama Penyewa", "Lama Sewa", "Total Biaya"]
    print("=========== Daftar Motor Sedang Disewa ===========")
    print(tabulate(rows, headers=headers, tablefmt="simple_grid"))


def menuTransaksi(daftarMotor, daftarSewa):
    while True:
        print()
        print("====== MENU SEWA & PENGEMBALIAN MOTOR ========")
        print("1. Sewa Motor")
        print("2. Kembalikan Motor")
        print("3. Lihat Daftar Motor Sedang Disewa")
        print("4. Kembali ke Menu Utama")

        pilihan = input("Pilih submenu Transaksi (1-4) = ").strip()
        print()

        if pilihan == "1":
            if prosesSewa(daftarMotor, daftarSewa):
                return True
        elif pilihan == "2":
            prosesPengembalian(daftarMotor, daftarSewa)
        elif pilihan == "3":
            tampilkanDaftarSewa(daftarMotor, daftarSewa)
        elif pilihan == "4":
            return False
        else:
            print("Pilihan yang Anda masukkan tidak valid.")

def main():
    daftarMotor = {
        "B 4512 TYZ": {
            "namaMotor": "Honda Vario 160",
            "jenisTransmisi": "Matic",
            "hargaSewaHarian": 120000,
            "statusKetersediaan": "Tersedia",
        },
        "D 3821 KLM": {
            "namaMotor": "Yamaha NMAX 155",
            "jenisTransmisi": "Matic",
            "hargaSewaHarian": 150000,
            "statusKetersediaan": "Tersedia",
        },
        "B 6104 PQR": {
            "namaMotor": "Honda Beat Street",
            "jenisTransmisi": "Matic",
            "hargaSewaHarian": 85000,
            "statusKetersediaan": "Disewa",
        },
        "D 2945 SXA": {
            "namaMotor": "Honda Supra X 125",
            "jenisTransmisi": "Bebek",
            "hargaSewaHarian": 80000,
            "statusKetersediaan": "Tersedia",
        },
        "F 5279 NCV": {
            "namaMotor": "Yamaha Vixion",
            "jenisTransmisi": "Kopling",
            "hargaSewaHarian": 110000,
            "statusKetersediaan": "Perawatan",
        },
    }

    daftarSewa = {
        "B 6104 PQR": {
            "namaPenyewa": "Rina Pratama",
            "namaMotor": "Honda Beat Street",
            "lamaSewa": 2,
            "totalBiaya": 170000,
        }
    }

    while True:
        print()
        print("==============================================")
        print("       SELAMAT DATANG DI RENTAL MOTOR         ")
        print("==============================================")
        print("List Menu:")
        print("1. List Rental Motor")
        print("2. Menambah Data Rental Motor")
        print("3. Update Data Rental Motor")
        print("4. Menghapus Data Motor")
        print("5. Sewa & Pengembalian Motor")
        print("6. Exit")

        pilihMenu = input("Pilih Menu yang akan Digunakan (1-6) = ").strip()
        print()

        if pilihMenu == "1":
            menuRead(daftarMotor)
        elif pilihMenu == "2":
            menuCreate(daftarMotor)
        elif pilihMenu == "3":
            menuUpdate(daftarMotor, daftarSewa)
        elif pilihMenu == "4":
            menuDelete(daftarMotor, daftarSewa)
        elif pilihMenu == "5":
            if menuTransaksi(daftarMotor, daftarSewa):
                print("Terima kasih, sampai jumpa!")
                break
        elif pilihMenu == "6":
            print("Exit dari Menu. Sampai jumpa!")
            break
        else:
            print("Pilihan yang Anda masukkan tidak valid.")

if __name__ == "__main__":
    main()
