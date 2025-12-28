def urunleri_goster(urunler):
    print("\n--- ÜRÜNLER ---")
    for urun in urunler:
        # Ürünün adını ve fiyatını yazdır
        print(f"ID: {urun['id']} - {urun['name']} - {urun['price']} TL (Stok: {urun['stock']})")

def urun_bul(urunler, urun_id):
    for urun in urunler:
        if urun['id'] == urun_id:
            return urun
    return None