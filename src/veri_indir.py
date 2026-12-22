"""Eğitim verisini indirir: DergiPark Türkçe–İngilizce bilimsel özetler (HuggingFace, CC BY-NC-SA 4.0).

    cd src
    python veri_indir.py          # data/tr/raw/{train,dev,test}.parquet  (~190 MB)

Yalnızca modelleri baştan eğitmek ya da değerlendirmeleri yeniden çalıştırmak için gerekir;
arayüz (app.py / baslat.bat) depodaki eğitilmiş modellerle bu veri olmadan çalışır.
"""
from __future__ import annotations

import sys
import urllib.request

from tr_corpus import TR

URL = "https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts/resolve/main/{}.parquet"


def main() -> None:
    raw = TR / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    for split in ("dev", "test", "train"):
        out = raw / f"{split}.parquet"
        if out.exists() and out.stat().st_size > 0:
            print(f"{out.name} zaten var, atlandı")
            continue
        print(f"{split}.parquet indiriliyor...", flush=True)
        tmp = out.with_suffix(".part")
        try:
            urllib.request.urlretrieve(URL.format(split), tmp)
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            sys.exit(f"İndirilemedi ({exc}). İnternet bağlantısını kontrol edip yeniden deneyin.")
        tmp.replace(out)
        print(f"  {out.stat().st_size / 1e6:.0f} MB → {out}")
    print("Tamam.")


if __name__ == "__main__":
    main()
