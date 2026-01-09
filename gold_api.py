import requests

ONS_TO_GRAM = 31.1035

# 🇹🇷 Kuyumcu / piyasa uyarlama katsayısı
MARKET_FACTOR = 1.93  

def get_gram_gold():
    """
    Gram altın fiyatını API üzerinden yaklaşık olarak hesaplar.
    Piyasa farkı MARKET_FACTOR ile ayarlanır.
    Manuel giriş her zaman mümkündür.
    """
    try:
        # Referans ons altın (yaklaşık)
        ons_usd = 2350  

        # USD → TL
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        r = requests.get(url, timeout=5)
        r.raise_for_status()

        usd_try = r.json()["rates"]["TRY"]

        gram_tl = (ons_usd * usd_try) / ONS_TO_GRAM
        gram_tl *= MARKET_FACTOR

        return round(gram_tl, 2)

    except Exception as e:
        print("API erişilemedi, manuel fiyat kullanılacak.")
        print("Hata:", e)
        return None


if __name__ == "__main__":
    print("Gram Altın (TL):", get_gram_gold())
