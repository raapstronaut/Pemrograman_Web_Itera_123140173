# Latihan Mandiri: Armada Truk Ekspedisi Kargo

from importlib import import_module

Kendaraan = import_module("03_inheritance").Kendaraan


class Truk(Kendaraan):
    def __init__(self, merek, model, tahun, kapasitas_maksimal_ton):
        super().__init__(merek, model, tahun)
        self.kapasitas_maksimal_ton = kapasitas_maksimal_ton
        self.muatan_saat_ini = 0.0

    def muat_barang(self, berat_ton):
        if berat_ton <= 0:
            print("Berat muatan harus lebih dari 0 ton!")
        elif self.muatan_saat_ini + berat_ton > self.kapasitas_maksimal_ton:
            print("Gagal: Muatan melebihi kapasitas maksimal truk!")
        else:
            self.muatan_saat_ini += berat_ton
            print(f"Berhasil memuat {berat_ton} ton barang.")

    def deskripsi(self):
        return (
            f"{super().deskripsi()} | "
            f"Muatan: {self.muatan_saat_ini}/{self.kapasitas_maksimal_ton} ton"
        )


if __name__ == "__main__":
    truk = Truk("Mitsubishi", "Canter", 2024, 5.0)

    print("--- INFORMASI TRUK ---")
    print(truk.deskripsi())

    print("\n--- UJI COBA MUAT BARANG ---")
    truk.muat_barang(2.0)
    truk.muat_barang(2.5)
    truk.muat_barang(1.0)

    print("\n--- KONDISI AKHIR TRUK ---")
    print(truk.deskripsi())