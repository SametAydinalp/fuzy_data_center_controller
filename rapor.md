🖥️ BULANIK MANTIK DERSİ – DÖNEM PROJESİ RAPORU
Akıllı Veri Merkezi Soğutma ve Enerji Yönetimi Kontrol Sistemi
1. Giriş ve Problem Tanımı
1.1. Gerçek Dünya Problemi
Günümüzde yapay zekâ, büyük veri ve bulut bilişim teknolojilerinin hızla büyümesi, veri merkezlerinin (Data Center) enerji tüketimini ve soğutma maliyetlerini kritik bir seviyeye getirmiştir. Sunucu odalarındaki işlemcilerin (CPU) ani yüklenmeleri, ortam sıcaklığını saniyeler içinde değiştirebilmektedir. Klasik termostat tabanlı soğutma sistemleri (Aç/Kapa veya sabit eşikli sistemler), bu ani dalgalanmalara optimize tepki verememekte, ya aşırı soğutma yaparak enerji israfına yol açmakta ya da geç tepki vererek donanım hasarlarına (overheating) sebep olmaktadır.
1.2. İlgili Giriş ve Çıkış Değişkenleri
Tasarlanan akıllı kontrol sisteminde kararlı bir soğutma ve enerji tasarrufu sağlamak adına 3 Giriş ve 1 Çıkış değişkeni tanımlanmıştır:
Giriş 1: Sunucu Raf Sıcaklığı (°C)
Giriş 2: İşlemci (CPU) Yükü (%)
Giriş 3: Dış Ortam Sıcaklığı (°C)
Çıkış (Output): Klima Fan Hızı (%)
1.3. Sistemin Bulanık Mantıkla Çözülmesinin Uygunluğu (Gerekçelendirme)
Veri merkezlerinde sadece anlık raf sıcaklığına bakarak soğutma yapmak yetersizdir. CPU yükünün gelecekteki ısı artış trendini göstermesi ve dış ortam sıcaklığının (free-cooling potansiyeli) soğutmaya olan doğal katkısı, sistemde doğrusal olmayan (non-linear) ve belirsiz bir dinamik yaratır. Klasik mantıktaki 'Sıcaklık 25°C ise fanı %50 çalıştır' gibi keskin kurallar, dışarısı 10°C iken de 40°C iken de aynı tepkiyi vereceğinden verimsizdir. Bulanık mantık, insan uzmanlığını ("İçerisi normalse ama CPU çok yoğundur ve dışarısı sıcaktır, o halde fanı önden hızlıya al") sözel olarak modellemeye izin verdiği ve geçişleri yumuşak (sürekli) yaptığı için bu problemin çözümü için en uygun yöntemdir.
2. Sistem Tasarımı
2.1. Giriş ve Çıkış Değişkenlerinin Dilsel Tanımlamaları
Sistemdeki her bir değişken için en az 3 dilsel tanımlama ve üyelik fonksiyonları alt sınırları şu şekildedir:
1. Sunucu Raf Sıcaklığı (Evrensel Küme: 15°C - 45°C):
• Dusuk: [15, 15, 25] (Üçgen Üyelik Fonksiyonu)
• Normal: [20, 28, 35] (Üçgen Üyelik Fonksiyonu)
• Kritik: [30, 38, 45, 45] (Yamuk Üyelik Fonksiyonu)
2. İşlemci (CPU) Yükü (Evrensel Küme: %0 - %100):
• Hafif: [0, 0, 40] (Üçgen Üyelik Fonksiyonu)
• Yogun: [30, 55, 80] (Üçgen Üyelik Fonksiyonu)
• Asiri: [70, 85, 100, 100] (Yamuk Üyelik Fonksiyonu)
3. Dış Ortam Sıcaklığı (Evrensel Küme: 10°C - 40°C):
• Serin: [10, 10, 22] (Üçgen Üyelik Fonksiyonu)
• Iliman: [18, 25, 32] (Üçgen Üyelik Fonksiyonu)
• Sicak: [28, 35, 40, 40] (Yamuk Üyelik Fonksiyonu)
4. [ÇIKIŞ] Klima Fan Hızı (Evrensel Küme: %0 - %100):
• Yavas: [0, 0, 40] (Üçgen Üyelik Fonksiyonu)
• Orta: [30, 50, 70] (Üçgen Üyelik Fonksiyonu)
• Hizli: [60, 80, 100, 100] (Yamuk Üyelik Fonksiyonu)
2.2. Kural Tabanı (Rule Base)
Sistemde hocanın isterlerine uygun olarak tam 15 adet IF-THEN kuralı kurgulanmıştır:
Kural 1: EĞER Raf Sıcaklığı Dusuk VE CPU Yükü Hafif VE Dış Sıcaklık Serin İSE Fan Yavas
Kural 2: EĞER Raf Sıcaklığı Dusuk VE CPU Yükü Hafif VE Dış Sıcaklık Iliman İSE Fan Yavas
Kural 3: EĞER Raf Sıcaklığı Dusuk VE CPU Yükü Yogun VE Dış Sıcaklık Serin İSE Fan Yavas
Kural 4: EĞER Raf Sıcaklığı Normal VE CPU Yükü Hafif VE Dış Sıcaklık Serin İSE Fan Yavas
Kural 5: EĞER Raf Sıcaklığı Normal VE CPU Yükü Hafif VE Dış Sıcaklık Iliman İSE Fan Orta
Kural 6: EĞER Raf Sıcaklığı Normal VE CPU Yükü Yogun VE Dış Sıcaklık Iliman İSE Fan Orta
Kural 7: EĞER Raf Sıcaklığı Normal VE CPU Yükü Yogun VE Dış Sıcaklık Sicak İSE Fan Hizli
Kural 8: EĞER Raf Sıcaklığı Normal VE CPU Yükü Asiri VE Dış Sıcaklık Sicak İSE Fan Hizli
Kural 9: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Hafif VE Dış Sıcaklık Serin İSE Fan Orta
Kural 10: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Hafif VE Dış Sıcaklık Sicak İSE Fan Hizli
Kural 11: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Yogun VE Dış Sıcaklık Serin İSE Fan Hizli
Kural 12: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Yogun VE Dış Sıcaklık Iliman İSE Fan Hizli
Kural 13: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Yogun VE Dış Sıcaklık Sicak İSE Fan Hizli
Kural 14: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Asiri VE Dış Sıcaklık Iliman İSE Fan Hizli
Kural 15: EĞER Raf Sıcaklığı Kritik VE CPU Yükü Asiri VE Dış Sıcaklık Sicak İSE Fan Hizli
2.3. Çıkarım Motoru ve Durulaştırma
Çıkarım Motoru: Kuralların birleşimi için Mamdani çıkarım modeli temel alınmıştır. Birden fazla kural tetiklendiğinde Maksimum (Mamdani Max-Min) kompozisyonu kullanılarak çıkış bulanık kümesi kümeleştirilmiştir.
Durulaştırma: Elde edilen bulanık alanın net bir çıkış değerine (sayısal fan hızı yüzdesi) dönüştürülmesi için Ağırlık Merkezi (Centroid) yöntemi kullanılmıştır. Ağırlık merkezi yöntemi, bulanık kümenin üyelik fonksiyonu altındaki toplam alanın geometrik merkezini bulma esasına dayanır.
3. Uygulama Detayları
Proje, tamamen Python dili kullanılarak geliştirilmiştir. Kullanılan temel kütüphaneler ve işlevleri şu şekildedir:
scikit-fuzzy: Bulanık evrensel kümelerinin, üyelik fonksiyonlarının, kural tabanının oluşturulması ve çıkarım işlemlerinin yürütülmesi için kullanılmıştır.
Streamlit: Kullanıcının girdileri manuel olarak değiştirebileceği slider'ları barındıran, anlık ve dinamik çıktı üreten modern grafiksel kullanıcı arayüzünü (GUI) sağlamıştır.
Matplotlib: Üyelik fonksiyonlarını ve durulaştırma sonucundaki Centroid çizgisini arayüz üzerinde grafiksel olarak görselleştirmek için entegre edilmiştir.
Numpy: Evrensel kümelerin sayısal dizilerini (çözünürlüğünü) oluşturmak için kullanılmıştır.
4. Test Sonuçları ve Analiz
Sistemin doğruluğunu kanıtlamak adına arayüz üzerinden 3 farklı senaryo test edilmiş ve sonuçlar gözlemlenmiştir:
Senaryo	Raf Sıcaklığı	CPU Yükü	Dış Sıcaklık	Hesaplanan Fan Hızı	Yorum ve Analiz
Senaryo 1
(Ekonomik)	18 °C
(Düşük)	% 15
(Hafif)	12 °C
(Serin)	% 14.22
(Yavaş)	Sunucular soğuk, yük az ve dışarısı serin olduğu için sistem fanı rölantiye alarak maksimum enerji tasarrufu sağlamıştır.
Senaryo 2
(Dengeli)	27 °C
(Normal)	% 55
(Yoğun)	24 °C
(Ilıman)	% 50.00
(Orta)	Standart operasyon durumu. Sistem dengeli soğutma modunda stabil ve optimum performansta çalışmıştır.
Senaryo 3
(Kritik)	42 °C
(Kritik)	% 95
(Aşırı)	38 °C
(Sıcak)	% 84.34
(Hızlı)	Donanımların zarar görmesini engellemek adına sistem anında fan hızını maksimum seviyeye yaklaştırarak acil soğutma başlatmıştır.

5. Sonuç ve Değerlendirme
5.1. Güçlü Yönler
Enerji Verimliliği: Sabit klimalar gibi sürekli %100 kapasitede çalışmak yerine, dış ortam sıcaklığından faydalanarak dinamik fan ayarı yapar ve karbon ayak izini azaltır.
Proaktif Tepki: Sadece anlık oda sıcaklığına değil, CPU yükünün değişimine de baktığı için ısı henüz rafa tamamen yayılmadan fan hızını arttırarak önleyici bir koruma hattı sağlar.
5.2. Zayıf Yönler ve Güncel Yaklaşımlar ile Kıyaslama
Sistemin temel zayıf yönü, üyelik fonksiyonlarının sınırlarının (örneğin hangi derecenin tam olarak normal veya kritik kabul edileceğinin) insan uzmanlığına ve tecrübesine göre elle belirlenmiş olmasıdır. Sistem, veri merkezinin değişen dinamiklerine göre kendi kendine öğrenme veya adaptasyon yeteneğine doğrudan sahip değildir.

Güncel Yaklaşımlar ile Kıyaslama: Modern endüstriyel uygulamalarda bu geleneksel bulanık mantık sistemleri, yapay sinir ağları (YSA) ile birleştirilerek ANFIS (Adaptive Neuro-Fuzzy Inference System) mimarisine dönüştürülmektedir. ANFIS sayesinde, geçmiş veri merkezleri log verilerinden yararlanılarak üyelik fonksiyonlarının sınırları ve kural ağırlıkları yapay zekâ tarafından otomatik olarak optimize edilmektedir.
Kaynakça
[1] Zadeh, L. A. (1965). "Fuzzy sets". Information and Control, 8(3), 338-353.
[2] Ross, T. J. (2010). Fuzzy Logic with Engineering Applications. John Wiley & Sons.
[3] Scikit-Fuzzy Documentation: https://pythonhosted.org/scikit-fuzzy/
[4] Streamlit API Reference: https://docs.streamlit.io/
