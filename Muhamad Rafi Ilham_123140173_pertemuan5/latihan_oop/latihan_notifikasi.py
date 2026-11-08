# Latihan Mandiri: Engine Dispatcher Multi-Saluran Notifikasi

class NotifikasiEmail:
    def kirim(self, pesan, penerima):
        print(f"[Email] Pesan untuk {penerima}: {pesan}")

class NotifikasiSMS:
    def kirim(self, pesan, penerima):
        print(f"[SMS] Pesan untuk {penerima}: {pesan}")

class NotifikasiWhatsApp:
    def kirim(self, pesan, penerima):
        print(f"[WhatsApp] Pesan untuk {penerima}: {pesan}")

def broadcast_pengumuman(daftar_channel, pesan):
    """Mengirim pesan ke seluruh channel notifikasi."""
    print("=== BROADCAST PENGUMUMAN ===")

    for channel, penerima in daftar_channel:
        channel.kirim(pesan, penerima)

if __name__ == "__main__":
    daftar_channel = [
        (NotifikasiEmail(), "muhamad.123140173@student.itera.ac.id"),
        (NotifikasiSMS(), "081319246278"),
        (NotifikasiWhatsApp(), "081319246278")
    ]

    pesan = "Pengumuman: Praktikum PAW dimulai pukul 18.30 WIB."

    broadcast_pengumuman(daftar_channel, pesan)