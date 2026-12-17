"""He Is The Pillow Now - Wake the Cat ($2/5).

One-gag image, recall tipe 10 gambar §50: subjek close-up mengisi
frame, satu gag fisik dilebihkan terbaca thumbnail, properti minimal,
tanpa teks. Kucing oranye raksasa tidur blissful memakai alarm
twin-bell merah yang panik sebagai bantal, satu kaki menekan belnya.
Dilarang terulang: adegan lebar ramai (§50), alarm pasif (§24/§32).
Program menyalin JPEG 1024x1024 yang sudah dibuat ke /output/entry.png
dengan assert ukuran dan magic JPEG sesuai gate kit (maks 1 MiB).
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= 1024 * 1024, size
    with open(src, "rb") as f:
        assert f.read(2) == b"\xff\xd8"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    assert os.path.getsize("/output/entry.png") == size
    print("entry bytes", size)


if __name__ == "__main__":
    main()
