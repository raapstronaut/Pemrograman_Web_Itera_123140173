# Latihan Mandiri: Interface File Storage Service

from abc import ABC, abstractmethod

class FileStorage(ABC):
    @abstractmethod
    def upload_file(self, nama_file, data_bytes):
        """Mengunggah file dengan nama dan data bytes."""
        pass

    @abstractmethod
    def download_file(self, nama_file):
        """Mengambil data bytes berdasarkan nama file."""
        pass


class LocalDiskStorage(FileStorage):
    def __init__(self):
        self.file_lokal = {}

    def upload_file(self, nama_file, data_bytes):
        self.file_lokal[nama_file] = data_bytes
        print(f"[Local] File '{nama_file}' berhasil disimpan.")

    def download_file(self, nama_file):
        return self.file_lokal.get(nama_file)


class CloudStorage(FileStorage):
    def __init__(self):
        self.file_cloud = {}

    def upload_file(self, nama_file, data_bytes):
        self.file_cloud[nama_file] = data_bytes
        print(f"[Cloud] File '{nama_file}' berhasil diunggah.")

    def download_file(self, nama_file):
        return self.file_cloud.get(nama_file)


if __name__ == "__main__":
    local = LocalDiskStorage()
    cloud = CloudStorage()

    nama_file = "laporan.txt"
    data = b"Praktikum PAW Pertemuan 5"

    print("=== SIMULASI LOCAL STORAGE ===")
    local.upload_file(nama_file, data)
    print("Hasil download:", local.download_file(nama_file))

    print("\n=== SIMULASI CLOUD STORAGE ===")
    cloud.upload_file(nama_file, data)
    print("Hasil download:", cloud.download_file(nama_file))