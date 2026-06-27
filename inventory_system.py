import datetime

# --- 1. PARENT CLASS: Produk Asas ---
class Produk:
    def __init__(self, id_produk, nama, harga_kos, harga_jual, stok):
        self.id = id_produk
        self.nama = nama
        self.harga_kos = harga_kos
        self.harga_jual = harga_jual
        self.stok = stok

    def kemas_kini_stok(self, kuantiti):
        """Menambah atau mengurangkan stok barang."""
        self.stok += kuantiti
        print(f"📦 Stok [{self.nama}] dikemas kini. Stok baharu: {self.stok}")

    def dapat_info(self):
        """Mengembalikan maklumat produk dalam bentuk teks bersih."""
        return f"ID: {self.id} | {self.nama:<15} | Harga: RM{self.harga_jual:.2f} | Stok: {self.stok}"


# --- 2. CHILD CLASS: Produk Digital (Inheritance) ---
# Produk digital tak perlukan pengurusan stok fizikal (stok sentiasa ada)
class ProdukDigital(Produk):
    def __init__(self, id_produk, nama, harga_kos, harga_jual, link_download):
        # Guna super() untuk warisi sifat Produk asas, set stok lalai kepada 9999
        super().__init__(id_produk, nama, harga_kos, harga_jual, stok=9999)
        self.link = link_download

    # Mengubah cara 'dapat_info' berfungsi khusus untuk produk digital (Polymorphism)
    def dapat_info(self):
        return f"ID: {self.id} | {self.nama:<15} (Digital) | Harga: RM{self.harga_jual:.2f} | Link: {self.link}"


# --- 3. MAIN CLASS: Sistem Pengurusan Inventori ---
class PengurusanInventori:
    def __init__(self):
        # Menyimpan semua objek produk di dalam satu senarai (List)
        self.senarai_produk = []
        self.total_keuntungan = 0.0

    def tambah_produk_baharu(self, produk_objek):
        """Memasukkan objek produk ke dalam sistem."""
        self.senarai_produk.append(produk_objek)
        print(f"✅ Produk '{produk_objek.nama}' berjaya didaftarkan ke dalam sistem.")

    def papar_semua_stok(self):
        """Memaparkan semua produk yang ada."""
        print("\n--- LAPORAN INVENTORI KEDAI ---")
        for p in self.senarai_produk:
            print(p.dapat_info())
        print("-------------------------------")

    def proses_pembelian(self, id_produk, kuantiti):
        """Menguruskan transaksi jualan, tolak stok, dan kira untung."""
        for p in self.senarai_produk:
            if p.id == id_produk:
                if p.stok >= kuantiti:
                    p.kemas_kini_stok(-kuantiti)  # Tolak stok
                    
                    # Kira untung: (Harga Jual - Harga Kos) * Kuantiti
                    untung_bersih = (p.harga_jual - p.harga_kos) * kuantiti
                    self.total_keuntungan += untung_bersih
                    
                    # Cetak Resit Korporat
                    self._cetak_resit(p.nama, kuantiti, p.harga_jual)
                    return
                else:
                    print(f"❌ Transaksi Gagal: Stok [{p.nama}] tidak mencukupi!")
                    return
        print("❌ Transaksi Gagal: ID Produk tidak wujud.")

    def _cetak_resit(self, nama_barang, kuantiti, harga):
        """Method dalaman (Helper) untuk cetak resit rasmi."""
        print("\n======= RESIT RASMI KEDAI =======")
        print(f"Tarikh: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Item  : {nama_barang} x{kuantiti}")
        print(f"Total : RM{harga * kuantiti:.2f}")
        print("=================================\n")


# --- 4. SIMULASI SISTEM (Jalankan Aplikasi) ---
if __name__ == "__main__":
    # Cipta sistem utama
    sistem_kedai = PengurusanInventori()

    # Cipta beberapa produk (Objek)
    barang1 = Produk("P001", "T-Shirt Sado", harga_kos=15.0, harga_jual=35.0, stok=50)
    barang2 = Produk("P002", "Botol Air 2L", harga_kos=8.0, harga_jual=20.0, stok=30)
    # Cipta produk digital menggunakan Child Class
    barang3 = ProdukDigital("D001", "E-Book Diet", harga_kos=0.0, harga_jual=15.0, link_download="download.com/diet")

    # Masukkan produk ke dalam sistem
    print("--- MEMASUKKAN DATA ---")
    sistem_kedai.tambah_produk_baharu(barang1)
    sistem_kedai.tambah_produk_baharu(barang2)
    sistem_kedai.tambah_produk_baharu(barang3)

    # Papar stok asal
    sistem_kedai.papar_semua_stok()

    # Simulasi pelanggan beli barang
    print("\n--- SIMULASI TRANSAKSI JUALAN ---")
    sistem_kedai.proses_pembelian("P001", 2)  # Beli 2 helai baju
    sistem_kedai.proses_pembelian("D001", 1)  # Beli 1 e-book

    # Papar stok akhir & prestasi kedai
    sistem_kedai.papar_semua_stok()
    print(f"📈 Jumlah Untung Bersih Kedai: RM{sistem_kedai.total_keuntungan:.2f}\n")