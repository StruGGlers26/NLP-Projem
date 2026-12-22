"""Metnin alanına göre BIO modeli seçme: fen → bugünkü modeller, diğer → tüm alanlarla eğitilenler."""
from __future__ import annotations

import pickle
from pathlib import Path

from tr_text import tr_lower


class DomainSwitch:
    """Alan, metnin tamamına bakılarak seçilir (kelime parçalarıyla çalışan doğrusal sınıflandırıcı)."""

    def __init__(self, clf, sci, other):
        self.clf, self.sci, self.other = clf, sci, other

    def is_science(self, text: str) -> bool:
        return bool(self.clf.predict([tr_lower(text)])[0])

    def pick(self, text: str):
        """Bu metin için kullanılacak model."""
        return self.sci if self.is_science(text) else self.other


class Merged:
    """Hibrit (diğer alanlar): CRF + CRF'nin boş bıraktığı yerlerde sözlük."""

    def __init__(self, crf, gaz):
        self.crf, self.gaz = crf, gaz

    def tag(self, tokens):
        from tr_silver import merge_tags
        return merge_tags(self.crf.tag(tokens), self.gaz.tag(tokens))


def load_bio(models_dir: Path) -> dict:
    """{"hybrid"|"crf"|"gazetteer": model}. Tüm alan modeli yoksa yalnız fen modelleri döner."""
    out = {}
    for k in ("hybrid", "crf", "gazetteer"):
        if (models_dir / f"{k}.pkl").exists():
            with open(models_dir / f"{k}.pkl", "rb") as f:
                out[k] = pickle.load(f)
    path = models_dir / "bio_diger.pkl"
    if path.exists():
        with open(path, "rb") as f:
            o = pickle.load(f)
        other = {"crf": o["crf"], "gazetteer": o["gazetteer"], "hybrid": Merged(o["crf"], o["gazetteer"])}
        out = {k: DomainSwitch(o["alan"], m, other[k]) for k, m in out.items()}
    return out


def model_for(model, text: str):
    """Alan seçimi yapan modelse bu metne uygun olanı, değilse modelin kendisi."""
    return model.pick(text) if hasattr(model, "pick") else model
