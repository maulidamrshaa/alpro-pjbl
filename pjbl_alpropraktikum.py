# Data paket layanan menggunakan list bersarang: [kode, nama_paket, tarif_per_m2]
PAKET_LUAS = [
    ["1", "Standard Clean", 3500],
    ["2", "Deep & Sanitizing Clean", 6000],
    ["3", "Post-Renovation Clean", 8500],
]

# List untuk menyimpan semua transaksi pesanan:
# [kode_order, nama_klien, alamat, nama_paket, luas_m2, kategori, biaya_tambahan, subtotal, potongan, total_akhir, metode_bayar, status_bayar]
riwayat_pesanan = []

# List untuk menyimpan ulasan jasa toko setelah pesanan selesai (berupa komentar saja):
# [kode_order, nama_klien, komentar]
daftar_review = []


# ==========================================
# 1. ALUR MENU UTAMA (main)
# ==========================================
def main():
    """Loop utama program."""
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Buat Pesanan Baru")
        print("2. Lihat Semua Pesanan")
        print("3. Lihat Review")
        print("4. Keluar")

        menu = input("Pilih menu (1/2/3/4): ").strip()

        if menu == "1":
            tambah_pesanan()
        elif menu == "2":
            lihat_semua_pesanan()
        elif menu == "3":
            lihat_review()
        elif menu == "4":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Menu tidak dikenal, silakan pilih 1, 2, 3, atau 4.")


# ==========================================
# 2. ALUR MENU 1 - BUAT PESANAN BARU
# ==========================================
def tampilkan_daftar_paket():
    """Menampilkan pilihan paket pembersihan per m² dari list."""
    print("\n" + "=" * 52)
    print("     PEMESANAN JASA PEMBERSIHAN (PER LUAS M²)")
    print("=" * 52)
    for paket in PAKET_LUAS:
        kode = paket[0]
        nama = paket[1].strip()
        tarif = paket[2]
        print(f"[{kode}] {nama} -> Rp{tarif:,}/m²")
    print("=" * 52)


def cari_paket(kode_input):
    """Mencari data paket dari list PAKET_LUAS berdasarkan kode."""
    for paket in PAKET_LUAS:
        if paket[0] == kode_input:
            return paket
    return None


def tentukan_kategori_rumah(luas_m2):
    """Menentukan kategori ukuran rumah dan biaya tambahan (jika ada)."""
    if luas_m2 <= 60:
        return "Tipe Kecil (<= 60 m²)", 0
    elif luas_m2 <= 120:
        return "Tipe Menengah (61 - 120 m²)", 20000
    else:
        return "Tipe Besar (> 120 m²)", 50000


def hitung_biaya_luas(tarif_m2, luas_m2, punya_member):
    """Menghitung subtotal, biaya tambahan ukuran, diskon, dan total akhir."""
    kategori, biaya_tambahan = tentukan_kategori_rumah(luas_m2)
    subtotal = int(tarif_m2 * luas_m2) + biaya_tambahan

    # Aturan diskon berbasis luas rumah dan status member
    if punya_member and luas_m2 >= 100:
        persen_diskon = 0.15
    elif punya_member or luas_m2 >= 120:
        persen_diskon = 0.10
    else:
        persen_diskon = 0.0

    potongan = int(subtotal * persen_diskon)
    total_akhir = subtotal - potongan

    return kategori, biaya_tambahan, subtotal, potongan, total_akhir


def proses_pembayaran(total_akhir):
    """Memproses pembayaran pesanan menggunakan metode Tunai atau QRIS."""
    print("\n--- PEMBAYARAN PESANAN ---")
    print(f"Total yang harus dibayar: Rp{total_akhir:,}")
    print("1. Tunai")
    print("2. QRIS")

    while True:
        pilihan = input("Pilih metode pembayaran (1/2): ").strip()
        if pilihan == "1":
            metode = "Tunai"
            while True:
                try:
                    uang_bayar = int(input("Masukkan jumlah uang tunai (Rp): ").strip())
                    if uang_bayar >= total_akhir:
                        kembalian = uang_bayar - total_akhir
                        print(f"Pembayaran Tunai diterima. Kembalian: Rp{kembalian:,}")
                        return metode, "Lunas"
                    print("Uang tunai kurang dari total tagihan. Coba lagi.")
                except ValueError:
                    print("Masukkan nominal angka bulat yang valid.")
        elif pilihan == "2":
            metode = "QRIS"
            print("Silakan pindai kode QRIS toko untuk nominal:")
            print(f"Nominal QRIS: Rp{total_akhir:,}")
            konfirmasi = input("Konfirmasi pembayaran QRIS sudah berhasil? (y/n): ").strip().lower()
            if konfirmasi == "y":
                print("Pembayaran QRIS berhasil dikonfirmasi.")
                return metode, "Lunas"
            print("Pembayaran QRIS belum dikonfirmasi. Silakan coba lagi atau pilih metode lain.")
        else:
            print("Pilihan tidak valid. Masukkan 1 untuk Tunai atau 2 untuk QRIS.")


def minta_komentar_jasa(pesanan):
    """Meminta komentar ulasan jasa toko setelah pesanan selesai dibuat."""
    while True:
        komentar = input("Tulis komentar ulasan jasa toko: ").strip()
        if komentar:
            break
        print("Komentar tidak boleh kosong.")

    daftar_review.append([pesanan[0], pesanan[1], komentar])
    print("Terima kasih! Komentar ulasan jasa toko berhasil disimpan.")


def tambah_pesanan():
    """Mengambil input pelanggan, memproses pembayaran, dan menyimpan pesanan baru."""
    tampilkan_daftar_paket()

    nama_klien = input("Nama pelanggan: ").strip().title()
    alamat = input("Alamat rumah: ").strip()

    while True:
        kode_paket = input("Pilih kode paket (1/2/3): ").strip()
        paket_terpilih = cari_paket(kode_paket)
        if paket_terpilih is not None:
            break
        print("Pilihan paket tidak valid. Masukkan 1, 2, atau 3.")

    while True:
        try:
            luas_m2 = float(input("Masukkan luas rumah (m², min. 10): "))
            if luas_m2 >= 10:
                break
            print("Luas rumah minimal 10 m².")
        except ValueError:
            print("Masukkan angka yang valid (contoh: 72 atau 85.5).")

    member_input = input("Apakah memiliki member? (y/n): ").strip().lower()
    punya_member = member_input == "y"

    nama_paket = paket_terpilih[1]
    tarif_m2 = paket_terpilih[2]

    kategori, biaya_tambahan, subtotal, potongan, total_akhir = hitung_biaya_luas(
        tarif_m2, luas_m2, punya_member
    )

    kode_order = f"M2-{len(riwayat_pesanan) + 1:03d}"

    print("\n--- RINCIAN PESANAN ---")
    print(f"Kode Order   : {kode_order}")
    print(f"Pelanggan    : {nama_klien}")
    print(f"Paket        : {nama_paket}")
    print(f"Luas Rumah   : {luas_m2:g} m² ({kategori})")
    print(f"Biaya Ekstra : Rp{biaya_tambahan:,}")
    print(f"Subtotal     : Rp{subtotal:,}")
    print(f"Diskon       : Rp{potongan:,}")
    print(f"Total Bayar  : Rp{total_akhir:,}")

    metode_bayar, status_bayar = proses_pembayaran(total_akhir)

    pesanan = [
        kode_order,
        nama_klien,
        alamat,
        nama_paket,
        luas_m2,
        kategori,
        biaya_tambahan,
        subtotal,
        potongan,
        total_akhir,
        metode_bayar,
        status_bayar,
    ]
    riwayat_pesanan.append(pesanan)

    print(f"Pembayaran   : {metode_bayar} ({status_bayar})")
    print("Status       : Pesanan selesai diproses.")

    beri_review = input(
        "\nApakah ingin memberikan komentar ulasan jasa toko sekarang? (y/n): "
    ).strip().lower()
    if beri_review == "y":
        minta_komentar_jasa(pesanan)


# ==========================================
# 3. ALUR MENU 2 - LIHAT SEMUA PESANAN
# ==========================================
def lihat_semua_pesanan():
    """Menampilkan seluruh pesanan yang tercatat beserta total omzet."""
    print("\n=== DAFTAR PESANAN BERBASIS LUAS RUMAH ===")
    if not riwayat_pesanan:
        print("Belum ada pesanan tercatat.")
        return

    total_omzet = 0
    for nomor, item in enumerate(riwayat_pesanan, start=1):
        print(
            f"{nomor}. [{item[0]}] {item[1]} | "
            f"{item[4]:g} m² | Bayar: Rp{item[9]:,} | {item[10]} ({item[11]})"
        )
        total_omzet += item[9]

    print("-" * 52)
    print(f"Total Transaksi : {len(riwayat_pesanan)}")
    print(f"Total Omzet     : Rp{total_omzet:,}")


# ==========================================
# 4. ALUR MENU 3 - LIHAT REVIEW
# ==========================================
def lihat_review():
    """Menampilkan seluruh komentar ulasan jasa toko yang telah diberikan."""
    print("\n=== DAFTAR ULASAN JASA TOKO ===")
    if not daftar_review:
        print("Belum ada komentar ulasan tercatat.")
        return

    for nomor, rev in enumerate(daftar_review, start=1):
        print(f"{nomor}. [{rev[0]}] {rev[1]}: \"{rev[2]}\"")

    print("-" * 52)
    print(f"Total Ulasan : {len(daftar_review)}")


# ==========================================
# 5. TITIK MULAI EKSEKUSI PROGRAM
# ==========================================
if __name__ == "__main__":
    main()
