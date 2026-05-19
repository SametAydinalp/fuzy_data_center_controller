import streamlit as st
import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl
import matplotlib.pyplot as plt

# 1. SAYFA AYARLARI VE BAŞLIK
st.set_page_config(page_title="Bulanık Mantık Veri Merkezi Kontrolü", layout="wide")
st.title("🖥️ Akıllı Veri Merkezi Soğutma Kontrol Sistemi")
st.write("Bulanık Mantık Dönem Projesi - Sunucu Odası Enerji ve Fan Yönetimi")
st.markdown("---")

# 2. BULANIK MANTIK MOTORUNUN KURULUMU
# Giriş ve Çıkış Evrensel Kümelerinin (Universe) Tanımlanması
# Girişler: Raf Sıcaklığı (15-45 °C), CPU Yükü (0-100 %), Dış Sıcaklık (10-40 °C)
# Çıkış: Fan Hızı (0-100 %)
raf_sicakligi = ctrl.Antecedent(np.arange(15, 46, 1), 'raf_sicakligi')
cpu_yuku = ctrl.Antecedent(np.arange(0, 101, 1), 'cpu_yuku')
dis_sicaklik = ctrl.Antecedent(np.arange(10, 41, 1), 'dis_sicaklik')
fan_hizi = ctrl.Consequent(np.arange(0, 101, 1), 'fan_hizi')

# 3. ÜYELİK FONKSİYONLARININ TANIMLANMASI (Üçgen ve Yamuk Fonksiyonlar)
# Raf Sıcaklığı Üyelik Fonksiyonları
raf_sicakligi['Dusuk'] = fuzz.trimf(raf_sicakligi.universe, [15, 15, 25])
raf_sicakligi['Normal'] = fuzz.trimf(raf_sicakligi.universe, [20, 28, 35])
raf_sicakligi['Kritik'] = fuzz.trapmf(raf_sicakligi.universe, [30, 38, 45, 45])

# CPU Yükü Üyelik Fonksiyonları
cpu_yuku['Hafif'] = fuzz.trimf(cpu_yuku.universe, [0, 0, 40])
cpu_yuku['Yogun'] = fuzz.trimf(cpu_yuku.universe, [30, 55, 80])
cpu_yuku['Asiri'] = fuzz.trapmf(cpu_yuku.universe, [70, 85, 100, 100])

# Dış Ortam Sıcaklığı Üyelik Fonksiyonları
dis_sicaklik['Serin'] = fuzz.trimf(dis_sicaklik.universe, [10, 10, 22])
dis_sicaklik['Iliman'] = fuzz.trimf(dis_sicaklik.universe, [18, 25, 32])
dis_sicaklik['Sicak'] = fuzz.trapmf(dis_sicaklik.universe, [28, 35, 40, 40])

# Çıkış: Fan Hızı Üyelik Fonksiyonları
fan_hizi['Yavas'] = fuzz.trimf(fan_hizi.universe, [0, 0, 40])
fan_hizi['Orta'] = fuzz.trimf(fan_hizi.universe, [30, 50, 70])
fan_hizi['Hizli'] = fuzz.trapmf(fan_hizi.universe, [60, 80, 100, 100])


# 4. KURAL TABANI OLUŞTURMA (TAM 15 ADET IF-THEN KURALI)
kurallar = [
    ctrl.Rule(raf_sicakligi['Dusuk'] & cpu_yuku['Hafif'] & dis_sicaklik['Serin'], fan_hizi['Yavas']),
    ctrl.Rule(raf_sicakligi['Dusuk'] & cpu_yuku['Hafif'] & dis_sicaklik['Iliman'], fan_hizi['Yavas']),
    ctrl.Rule(raf_sicakligi['Dusuk'] & cpu_yuku['Yogun'] & dis_sicaklik['Serin'], fan_hizi['Yavas']),
    ctrl.Rule(raf_sicakligi['Normal'] & cpu_yuku['Hafif'] & dis_sicaklik['Serin'], fan_hizi['Yavas']),
    ctrl.Rule(raf_sicakligi['Normal'] & cpu_yuku['Hafif'] & dis_sicaklik['Iliman'], fan_hizi['Orta']),
    ctrl.Rule(raf_sicakligi['Normal'] & cpu_yuku['Yogun'] & dis_sicaklik['Iliman'], fan_hizi['Orta']),
    ctrl.Rule(raf_sicakligi['Normal'] & cpu_yuku['Yogun'] & dis_sicaklik['Sicak'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Normal'] & cpu_yuku['Asiri'] & dis_sicaklik['Sicak'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Hafif'] & dis_sicaklik['Serin'], fan_hizi['Orta']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Hafif'] & dis_sicaklik['Sicak'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Yogun'] & dis_sicaklik['Serin'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Yogun'] & dis_sicaklik['Iliman'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Yogun'] & dis_sicaklik['Sicak'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Asiri'] & dis_sicaklik['Iliman'], fan_hizi['Hizli']),
    ctrl.Rule(raf_sicakligi['Kritik'] & cpu_yuku['Asiri'] & dis_sicaklik['Sicak'], fan_hizi['Hizli'])
]

# Kontrol Sisteminin ve Simülasyonun Bağlanması
sogutma_ctrl = ctrl.ControlSystem(kurallar)
sogutma_sim = ctrl.ControlSystemSimulation(sogutma_ctrl)


# 5. STREAMLIT ARAYÜZ TASARIMI (GUI İSTERLERİ)
# Sol Panel: Giriş Parametreleri (Slider'lar)
st.sidebar.header("🎛️ Giriş Parametrelerini Ayarla")

girdi_raf = st.sidebar.slider("Sunucu Raf Sıcaklığı (°C)", 15, 45, 25)
girdi_cpu = st.sidebar.slider("İşlemci (CPU) Yükü (%)", 0, 100, 40)
girdi_dis = st.sidebar.slider("Dış Ortam Sıcaklığı (°C)", 10, 40, 20)

st.sidebar.markdown("---")
hesapla_btn = st.sidebar.button("⚙️ Çıktıyı Hesapla", use_container_width=True)

# Girdileri sisteme aktarma
sogutma_sim.input['raf_sicakligi'] = girdi_raf
sogutma_sim.input['cpu_yuku'] = girdi_cpu
sogutma_sim.input['dis_sicaklik'] = girdi_dis

# 6. BULANIK ÇIKARIM VE DURULAŞTIRMA (CENTROID METODU)
try:
    sogutma_sim.compute()
    output_fan = sogutma_sim.output['fan_hizi']
except Exception as e:
    output_fan = 0
    st.error(f"Hesaplama hatası meydana geldi: {e}")

# Üst Panel: Sonuç Ekranı
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Sistem Çıktısı (Anlık Durulaştırma)")
    st.metric(label="Hesaplanan Klima Fan Hızı (RPM / %)", value=f"% {output_fan:.2f}")
    st.info("Durulaştırma Yöntemi: Ağırlık Merkezi (Centroid) Metodu")

with col2:
    st.subheader("📜 Aktif Kural Analizi")
    st.write("Mevcut girdi değerlerine göre tetiklenen kural tabanınız arka planda çalıştırılarak ağırlık merkezine yansıtılmıştır.")
    
    # Tetiklenen kuralları dille gösterme amaçlı şık bir expander
    with st.expander("Tüm 15 Kural Listesini Gör"):
        for i, kural in enumerate(kurallar, 1):
            st.text(f"Kural {i}: {kural}")

st.markdown("---")

# 7. GRAFİKSEL GÖSTERİMLER (MATPLOTLIB ENTEGRASYONU)
st.subheader("📈 Üyelik Fonksiyonları ve Grafiksel Analiz")

# Grafiklerin Çizimi
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
plt.subplots_adjust(hspace=0.4, wspace=0.3)

# Raf Sıcaklığı Grafiği
axs[0, 0].plot(raf_sicakligi.universe, fuzz.trimf(raf_sicakligi.universe, [15, 15, 25]), 'b', label='Dusuk')
axs[0, 0].plot(raf_sicakligi.universe, fuzz.trimf(raf_sicakligi.universe, [20, 28, 35]), 'g', label='Normal')
axs[0, 0].plot(raf_sicakligi.universe, fuzz.trapmf(raf_sicakligi.universe, [30, 38, 45, 45]), 'r', label='Kritik')
axs[0, 0].axvline(x=girdi_raf, color='purple', linestyle='--', label=f'Giriş: {girdi_raf}')
axs[0, 0].set_title('Sunucu Raf Sıcaklığı üyelik Fonksiyonu')
axs[0, 0].legend()

# CPU Yükü Grafiği
axs[0, 1].plot(cpu_yuku.universe, fuzz.trimf(cpu_yuku.universe, [0, 0, 40]), 'b', label='Hafif')
axs[0, 1].plot(cpu_yuku.universe, fuzz.trimf(cpu_yuku.universe, [30, 55, 80]), 'g', label='Yogun')
axs[0, 1].plot(cpu_yuku.universe, fuzz.trapmf(cpu_yuku.universe, [70, 85, 100, 100]), 'r', label='Asiri')
axs[0, 1].axvline(x=girdi_cpu, color='purple', linestyle='--', label=f'Giriş: {girdi_cpu}')
axs[0, 1].set_title('CPU Yükü üyelik Fonksiyonu')
axs[0, 1].legend()

# Dış Ortam Sıcaklığı Grafiği
axs[1, 0].plot(dis_sicaklik.universe, fuzz.trimf(dis_sicaklik.universe, [10, 10, 22]), 'b', label='Serin')
axs[1, 0].plot(dis_sicaklik.universe, fuzz.trimf(dis_sicaklik.universe, [18, 25, 32]), 'g', label='Iliman')
axs[1, 0].plot(dis_sicaklik.universe, fuzz.trapmf(dis_sicaklik.universe, [28, 35, 40, 40]), 'r', label='Sicak')
axs[1, 0].axvline(x=girdi_dis, color='purple', linestyle='--', label=f'Giriş: {girdi_dis}')
axs[1, 0].set_title('Dış Ortam Sıcaklığı üyelik Fonksiyonu')
axs[1, 0].legend()

# Çıktı: Fan Hızı Grafiği ve Centroid Gösterimi
axs[1, 1].plot(fan_hizi.universe, fuzz.trimf(fan_hizi.universe, [0, 0, 40]), 'b', label='Yavas')
axs[1, 1].plot(fan_hizi.universe, fuzz.trimf(fan_hizi.universe, [30, 50, 70]), 'g', label='Orta')
axs[1, 1].plot(fan_hizi.universe, fuzz.trapmf(fan_hizi.universe, [60, 80, 100, 100]), 'r', label='Hizli')
axs[1, 1].axvline(x=output_fan, color='black', linestyle='-', linewidth=2, label=f'Centroid: %{output_fan:.1f}')
axs[1, 1].set_title('Çıktı: Klima Fan Hızı')
axs[1, 1].legend()

# Grafikleri ekrana basma
st.pyplot(fig)