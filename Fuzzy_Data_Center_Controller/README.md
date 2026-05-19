# Akıllı Veri Merkezi Soğutma Kontrolcüsü (Fuzzy Logic)

Bu proje, Bulanık Mantık (Fuzzy Logic) teorisi kullanılarak veri merkezlerindeki sunucu raflarının sıcaklığını, işlemci yükünü ve dış ortam sıcaklığını analiz ederek optimum fan hızını belirleyen bir bulanık kontrolcü sistemidir.

## Proje Özellikleri
- **3 Giriş Değişkeni:** Sunucu Raf Sıcaklığı, CPU Yükü, Dış Ortam Sıcaklığı
- **1 Çıkış Değişkeni:** Klima Fan Hızı (RPM)
- **Kural Tabanı:** 15 adet aktif `IF-THEN` kural yapısı
- **Durulaştırma Metodu:** Ağırlık Merkezi (Centroid) yöntemi
- **Arayüz:** Streamlit tabanlı dinamik GUI

## Kurulum ve Çalıştırma
1. Gerekli kütüphaneleri yükleyin: `pip install -r requirements.txt`
2. Uygulamayı başlatın: `streamlit run app.py`