import json
import os

def oku(dosya_yolu):
    if not os.path.exists(dosya_yolu):
        return [] # Dosya yoksa boş liste ver
    with open(dosya_yolu, "r") as f:
        return json.load(f)

def kaydet(dosya_yolu, veri):
    with open(dosya_yolu, "w") as f:
        json.dump(veri, f, indent=4)