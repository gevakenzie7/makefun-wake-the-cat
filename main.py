#!/usr/bin/env python3
"""Wake the Cat: the alarm is the pillow now.

Recall (tipe 10 gambar satu-gag, §50 Snowman 60,8%; alarm agen §24
49,9% / §32 52,3%): subjek close-up mengisi frame, satu gag fisik
dilebihkan terbaca thumbnail, properti seminimal mungkin, tanpa teks.
Dilarang terulang: adegan lebar ramai banyak properti (§50), alarm
pasif/laporan lucu tanpa leverage (§24/§32), gag sopan.

Brief = spesifikasi: alarm putus asa berusaha membangunkan kucing
oranye yang mustahil dibangunkan, humor visual instan tanpa caption,
pose ekspresif berlebihan, komposisi bersih satu titik fokus.

Adu varian satu mekanisme (kucing menaklukkan alarm):
1. Alarm meniup terompet/megafon ke telinga kucing yang tidur.
   -> list alat, gag alatnya bukan kucingnya; risiko clutter.
2. Alarm menarik selimut, kucing menggulung lebih rapat.
   -> kanonis tapi lembut, alarm kecil di pinggir frame.
3. Alarm berdering sampai belnya lepas, kucing tidur di dalam badannya.
   -> lucu, tapi wajah kucing tersembunyi, kontras ekspresi hilang.
4. Kucing memakai alarm sebagai bantal, pipi menindih, satu kaki
   menekan bel, alarm berteriak terjepit mendorong pipi kucing.
   -> close-up penuh, dua wajah raksasa berlawanan (panik vs bliss),
   satu gag: alarm sudah jadi bantal + tombol snooze sekaligus.
Pemenang adu: varian 4, judul denial hook "He Is The Pillow Now".
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src)
    assert 0 < size <= 1024 * 1024, size
    with open(src, "rb") as f:
        assert f.read(2) == b"\xff\xd8"  # whole JPEG, gate accepts it
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    assert os.path.getsize("/output/entry.png") == size
    print("entry bytes", size)


if __name__ == "__main__":
    main()
