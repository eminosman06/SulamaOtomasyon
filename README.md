# 💧 DSI Sulama AI - Türkiye'ye Özel Akıllı Sulama Sistemi

## 🌾 Proje Hakkında

DSI Sulama AI, Türkiye'nin 81 ili için özelleştirilmiş, TAGEM suET metodolojisi referans alınarak geliştirilmiş akıllı sulama hesaplama sistemidir. Penman-Monteith denklemi kullanarak bilimsel sulama önerileri sunar.

### 🎯 **Ana Hedef**
Türk çiftçilerine bölgesel toprak tipleri, iklim verileri ve modern sulama teknikleri ile optimize edilmiş sulama planları sunmak.

## ✨ Özellikler

### 🌍 **Türkiye'ye Özel Coğrafi Destek**
- ✅ **81 Türk şehri** tam koordinat ve iklim verileri
- ✅ **Bölgesel toprak tipi önceliklendirmesi** (şehir seçimi ile otomatik)
- ✅ **28 farklı toprak türü** (22 ana + 6 karışım toprak)
- ✅ **7 iklim bölgesi** desteği (Akdeniz, Karadeniz, İç Anadolu, vb.)

### 🌱 **Gelişmiş Bitki ve Toprak Sistemi**
- ✅ **60+ Türk tarım bitki türü** (Tahıllar, Sebzeler, Meyveler, Endüstriyel)
- ✅ **Karışım toprak tipleri**: Kumlu-tınlı, Killi-tınlı, Siltli-tınlı, vb.
- ✅ **Büyüme dönemleri**: Başlangıç, Gelişim, Orta dönem, Son dönem
- ✅ **Toprak verimi katsayıları**: 0.45-0.90 arası optimizasyon

### 🔬 **Bilimsel Hesaplama Motoru**
- ✅ **Penman-Monteith denklemi** (FAO56 standardı)
- ✅ **TAGEM suET metodolojisi** uyumlu hesaplamalar
- ✅ **Gerçek zamanlı hava durumu** entegrasyonu
- ✅ **Sensör simülasyonu**: Toprak nemi, sıcaklık, nem, rüzgar

### 🎛️ **Akıllı Kullanıcı Arayüzü**
- ✅ **Otomatik şehir-toprak eşleştirme**: Şehir seçince bölgesel topraklar öne çıkar
- ✅ **GPS konum desteği**: Otomatik koordinat alma
- ✅ **Gerçek zamanlı hesaplama**: Değer değişikliğinde otomatik güncelleme
- ✅ **Modern responsive tasarım**: Mobil uyumlu

### 📊 **Analiz ve Raporlama**
- ✅ **Maliyet analizi**: Günlük/haftalık/aylık su maliyeti
- ✅ **Sulama programı**: Optimal zamanlama önerileri
- ✅ **Karşılaştırma modülü**: API vs manuel sensör verileri
- ✅ **Verimlilik analizi**: Farklı sulama sistemleri karşılaştırması

## 🛠️ Teknoloji Stack

### **Backend**
- **Flask** (Python web framework)
- **Penman-Monteith** hesaplama motoru
- **OpenWeatherMap API** entegrasyonu
- **RESTful API** mimarisi

### **Frontend**
- **HTML5/CSS3** (Modern tasarım)
- **Vanilla JavaScript** (Reaktif arayüz)
- **Responsive Design** (Mobil uyumlu)

### **Veri Kaynakları**
- **TurkeyData**: 81 şehir koordinatları ve toprak verileri
- **CropDatabase**: 60+ bitki türü ve katsayıları
- **WeatherAPI**: Gerçek zamanlı meteoroloji verileri

## 📁 Proje Yapısı

```
DsiSulamaAi/
├── 📄 README.md                    # Proje dokümantasyonu
├── 📄 requirements.txt             # Python bağımlılıkları
├── 📄 .env.example                 # Çevre değişkenleri şablonu
├── 📄 .gitignore                   # Git ignore kuralları
├── 🐍 app.py                       # Ana Flask uygulaması
├── ⚙️ config.py                    # Sistem konfigürasyonu
│
├── 📁 data_sources/                # Veri kaynakları
│   └── turkey_data.py              # Türkiye coğrafi ve toprak veritabanı
│
├── 📁 models/                      # Hesaplama modelleri
│   ├── irrigation_model.py         # Penman-Monteith sulama motoru
│   ├── crop_database.py            # Bitki veritabanı ve katsayıları
│   └── __init__.py
│
├── 📁 utils/                       # Yardımcı araçlar
│   ├── weather_api.py              # Hava durumu API entegrasyonu
│   ├── calculations.py             # Hesaplama yardımcıları
│   └── __init__.py
│
├── 📁 static/                      # Statik dosyalar
│   ├── css/modern-style.css        # Modern CSS tasarımı
│   └── js/app.js                   # Reaktif JavaScript uygulaması
│
└── 📁 templates/                   # HTML şablonları
    └── index.html                  # Ana kullanıcı arayüzü
```

## 🚀 Kurulum ve Çalıştırma

### 1. **Projeyi İndirin**
```bash
git clone [repository-url]
cd DsiSulamaAi
```

### 2. **Gereksinimleri Yükleyin**
```bash
pip install flask requests numpy python-dotenv
# veya
pip install -r requirements.txt
```

### 3. **Çevre Değişkenlerini Ayarlayın**
```bash
# .env dosyası oluşturun
cp .env.example .env

# API anahtarlarınızı ekleyin
OPENWEATHER_API_KEY=your-api-key-here
SECRET_KEY=your-secret-key
```

### 4. **Uygulamayı Başlatın**
```bash
python app.py
```

### 5. **Tarayıcıda Açın**
```
http://localhost:5000
```

## � Kullanım Kılavuzu

### **1. Temel Bilgiler**
- **Kullanıcı adı**: İsteğe bağlı tanımlama
- **Tarla alanı**: m² cinsinden tarla büyüklüğü
- **Konum**: Şehir seçimi veya GPS ile otomatik

### **2. Akıllı Şehir-Toprak Seçimi**
```
İzmir seçildiğinde → Otomatik olarak gösterilir:
🌟 Bu Bölgede Yaygın Topraklar
  - Akdeniz Kırmızısı (Güney sahil)
  - Alüvyal Topraklar (Akarsu ağızları)  
  - Tınlı Toprak (İdeal tarım)
  - Kumlu Tınlı Toprak
```

### **3. Bitki ve Büyüme Ayarları**
- **Bitki türü**: 60+ seçenek (Buğday, Mısır, Domates, vb.)
- **Büyüme dönemi**: Başlangıç → Gelişim → Orta → Son
- **Ekim tarihi**: Hesaplamalarda referans

### **4. Sulama Sistemi Konfigürasyonu**
- **Sistem türü**: Damla, Yağmurlama, Salma, Mikro
- **Akış hızı**: L/s cinsinden kapasite
- **Sistem verimi**: % cinsinden verimlilik

### **5. Sensör Verileri Simülasyonu**
```
🎛️ Manuel Kontroller:
- Toprak Nemi: 0-100% (optimal: 60-80%)
- Sıcaklık: -10°C to 50°C
- Hava Nemi: 10-100%
- Işık Şiddeti: 0-100%
- Rüzgar Hızı: 0-30 km/h
```

### **6. Hesaplama ve Sonuçlar**
- **Anında hesaplama**: Değer değişikliğinde otomatik
- **Karşılaştırma**: API vs Manuel sensör verileri
- **Raporlar**: Detaylı analiz ve öneriler

## 🧮 Bilimsel Metodoloji

### **Penman-Monteith Denklemi (FAO56)**
```
ET0 = (0.408 × Δ × (Rn - G) + γ × 900/(T+273) × u2 × (es - ea)) / (Δ + γ × (1 + 0.34 × u2))

Burada:
- ET0 = Referans evapotranspirasyon (mm/gün)
- Δ = Doymuş buhar basıncı eğrisi eğimi (kPa/°C)
- Rn = Net radyasyon (MJ/m²/gün)
- G = Toprak ısı akısı (MJ/m²/gün)
- T = Ortalama sıcaklık (°C)
- u2 = 2m yükseklikteki rüzgar hızı (m/s)
- es = Doymuş buhar basıncı (kPa)
- ea = Gerçek buhar basıncı (kPa)
- γ = Psikrometrik sabit (kPa/°C)
```

### **Bitki Su İhtiyacı Hesabı**
```
ETc = ET0 × Kc × Ks

Burada:
- ETc = Bitki evapotranspirasyonu (mm/gün)
- Kc = Bitki katsayısı (büyüme dönemine göre)
- Ks = Su stresi katsayısı (toprak nemine göre)
```

### **Sulama Miktarı Optimizasyonu**
```
İrrigasyon = (ETc × Alan × LR) / (IE × EU)

Burada:
- LR = Yıkama gereksinimi oranı
- IE = Sulama sistemi verimi
- EU = Su uygulama tekdüzeliği
```

## � Desteklenen Bitki Türleri

### **Tahıllar ve Baklagiller**
| Bitki | Kc (Başlangıç) | Kc (Gelişim) | Kc (Orta) | Kc (Son) |
|-------|----------------|--------------|-----------|----------|
| Buğday | 0.40 | 0.70 | 1.15 | 0.40 |
| Arpa | 0.30 | 0.65 | 1.15 | 0.40 |
| Mısır | 0.30 | 0.70 | 1.20 | 0.60 |
| Pirinç | 1.05 | 1.20 | 1.20 | 0.90 |
| Nohut | 0.40 | 0.80 | 1.15 | 0.35 |

### **Sebzeler**
| Bitki | Kc (Başlangıç) | Kc (Gelişim) | Kc (Orta) | Kc (Son) |
|-------|----------------|--------------|-----------|----------|
| Domates | 0.60 | 0.80 | 1.15 | 0.80 |
| Patates | 0.50 | 0.75 | 1.15 | 0.75 |
| Soğan | 0.70 | 0.85 | 1.05 | 0.75 |
| Biber | 0.60 | 0.80 | 1.05 | 0.90 |
| Patlıcan | 0.60 | 0.80 | 1.05 | 0.90 |

### **Meyveler ve Endüstriyel Bitkiler**
| Bitki | Kc (Başlangıç) | Kc (Gelişim) | Kc (Orta) | Kc (Son) |
|-------|----------------|--------------|-----------|----------|
| Pamuk | 0.60 | 0.85 | 1.15 | 0.70 |
| Ayçiçeği | 0.35 | 0.75 | 1.15 | 0.35 |
| Şeker Pancarı | 0.50 | 0.75 | 1.20 | 0.90 |
| Üzüm | 0.30 | 0.70 | 0.85 | 0.45 |

## 🗺️ Türkiye Coğrafi Desteği

### **Bölgesel Toprak Eşleştirmesi**
```
🏔️ Akdeniz Bölgesi:
- Adana → Alüvyal, Akdeniz Kırmızısı, Tınlı
- Antalya → Akdeniz Kırmızısı, Kireçsiz Kahverengi
- Mersin → Alüvyal, Akdeniz Kırmızısı, Siltli Tınlı

⛰️ Karadeniz Bölgesi:
- Samsun → Çernozem, Alüvyal, Kahverengi Orman
- Trabzon → Kahverengi Orman, Çernozem, Organik
- Rize → Kahverengi Orman, Organik, Turba Tınlı

🌾 İç Anadolu:
- Ankara → Kestane, Step, Tınlı
- Konya → Kestane, Step, Kireç Toprakları
- Kayseri → Volkanik, Kestane, Tınlı
```

### **28 Toprak Türü Desteği**
```
📋 Ana Gruplar (4): Tınlı, Killi, Kumlu, Siltli
🌍 Türkiye Tipleri (18): Alüvyal, Çernozem, Kestane, vb.
🌾 Karışım Topraklar (6): Kumlu-Tınlı, Killi-Tınlı, vb.
```

## 🔧 API Endpoint'leri

### **Ana Hesaplama API'leri**
```
POST /api/calculate              # Ana sulama hesaplama
POST /compare_calculations       # API vs Manuel karşılaştırma
POST /api/weather               # Hava durumu verisi
GET  /api/forecast/<days>       # Hava durumu tahmini
```

### **Veri API'leri**
```
GET /api/city-soil-types/<şehir>  # Şehir-toprak eşleştirme
GET /api/all-soil-types          # Tüm toprak tipleri
GET /api/crop-info/<bitki>       # Bitki detayları
GET /api/debug-info              # Sistem durumu
```

## 💡 Akıllı Özellikler

### **🌟 Bölgesel Önceliklendirme**
- Şehir seçildiğinde o bölgenin yaygın toprak tipleri öne çıkar
- Diğer toprak tipleri hala seçilebilir durumda kalır
- Coğrafi gerçeklik ile optimize edilmiş seçenekler

### **⚡ Gerçek Zamanlı Hesaplama**
- Otomatik hesaplama seçeneği
- Değer değişikliğinde anında güncelleme
- Manuel ve otomatik mod arasında geçiş

### **📊 Karşılaştırmalı Analiz**
- API hava durumu vs Manuel sensör verileri
- Farklı sulama sistemlerinin verimlilik analizi
- Maliyet-fayda karşılaştırması

### **🎯 Akıllı Öneriler**
```
💧 Su Durumu: "Toprak nemi düşük, sulama öneriliyor"
🌡️ İklim Uyarısı: "Yüksek sıcaklık, sulama sıklığını artırın"
⏰ Zamanlama: "En uygun sulama zamanı: 06:00-08:00"
💰 Maliyet: "Damla sulama ile %30 su tasarrufu sağlayabilirsiniz"
```

## 📊 Teknik Özellikler

### **Performans**
- **Hesaplama süresi**: <100ms
- **Dosya sayısı**: 27 temizlenmiş dosya
- **API yanıt süresi**: <200ms
- **Desteklenen eşzamanlı kullanıcı**: 100+

### **Doğruluk**
- **Penman-Monteith**: FAO56 standardına uygun
- **Coğrafi veriler**: %100 Türkiye kapsamı (81 şehir)
- **Toprak tipleri**: 28 çeşit tam teknik özellikler
- **Bitki katsayıları**: TAGEM suET uyumlu

## 🔮 Gelecek Geliştirmeler

### **Kısa Vadeli (1-3 ay)**
- [ ] **PostgreSQL veritabanı** entegrasyonu
- [ ] **PDF rapor** çıktısı
- [ ] **Kullanıcı hesapları** ve geçmiş kayıtlar
- [ ] **E-posta bildirimleri** (sulama zamanı)

### **Orta Vadeli (3-6 ay)**
- [ ] **Mobil uygulama** (React Native)
- [ ] **IoT sensör entegrasyonu** (LoRaWAN)
- [ ] **Uydu görüntü analizi** (NDVI)
- [ ] **Makine öğrenmesi** modelleri

### **Uzun Vadeli (6+ ay)**
- [ ] **Blockchain** tabanlı su hakları yönetimi
- [ ] **AI chat bot** tarımsal danışmanlık
- [ ] **Drone entegrasyonu** (otomatik veri toplama)
- [ ] **Kooperatif yönetim** sistemi

## 📚 Referanslar ve Kaynaklar

### **Bilimsel Kaynaklar**
- **FAO Irrigation and Drainage Paper 56**: Crop evapotranspiration guidelines
- **TAGEM suET**: Tarımsal Araştırmalar ve Politikalar Genel Müdürlüğü
- **Penman-Monteith Equation**: Reference evapotranspiration (1998)
- **CropWAT 8.0**: FAO irrigation planning software methodology

### **Veri Kaynakları**
- **OpenWeatherMap API**: Gerçek zamanlı hava durumu verileri
- **Meteoroloji Genel Müdürlüğü**: Türkiye iklim verileri referansı
- **Tarım ve Orman Bakanlığı**: Bitki su gereksinimleri kılavuzu
- **TÜİK Tarım İstatistikleri**: Türkiye tarımsal üretim verileri

## 🤝 Katkıda Bulunma

### **Geliştirici Katkıları**
1. **Fork** edin → `git fork repository`
2. **Feature branch** oluşturun → `git checkout -b feature/yeni-ozellik`
3. **Değişiklikleri commit** edin → `git commit -am 'Yeni özellik: X eklendi'`
4. **Branch'i push** edin → `git push origin feature/yeni-ozellik`
5. **Pull Request** oluşturun

### **Tarımsal Uzman Katkıları**
- Bölgesel bitki türlerinin eklenmesi
- Toprak tipi verilerinin doğrulanması
- Sulama yöntemlerinin optimizasyonu
- Saha testleri ve geri bildirimler

## 📞 İletişim ve Destek

### **Teknik Destek**
- **Proje Durumu**: Aktif geliştirme
- **Versiyon**: v2.0 (Türkiye Özel)
- **Son Güncelleme**: Ağustos 2025
- **Lisans**: MIT License

### **Topluluk**
Bu proje Türk tarım sektörünün dijital dönüşümü için geliştirilmiştir. TAGEM metodolojisi referans alınarak bilimsel sulama optimizasyonu hedeflenmektedir.

---

## 🏆 Proje Başarıları

✅ **81 Türk şehri** tam coğrafi destek  
✅ **60+ bitki türü** detaylı katsayılarla  
✅ **28 toprak tipi** karışım topraklar dahil  
✅ **Akıllı şehir-toprak** eşleştirmesi  
✅ **Penman-Monteith** bilimsel hesaplama  
✅ **TAGEM suET** metodoloji uyumluluğu  
✅ **Modern responsive** kullanıcı arayüzü  
✅ **Gerçek zamanlı** hesaplama sistemi  

---

💧 **DSI Sulama AI** - Türkiye Tarımının Akıllı Sulama Partneri

*"Her damla su değerlidir, her hesaplama bilimseldir, her öneri sürdürülebilirdir."*
- Toprak nemi durumuna göre sulama önerileri
- Hava durumu koşullarına göre uyarılar
- Optimal sulama zamanı önerileri

### **Maliyet Analizi**
- Günlük, haftalık, aylık su maliyeti
- Farklı sulama yöntemlerinin verimlilik karşılaştırması

### **Gerçek Zamanlı Veriler**
- Hava durumu API entegrasyonu
- GPS konum desteği
- Otomatik hesaplama seçeneği

## 📚 Referanslar
- **TAGEM suET**: Tarımsal Araştırmalar ve Politikalar Genel Müdürlüğü Su ve Toprak Hesaplama Sistemi
- **FAO Irrigation and Drainage Paper 56**: Crop evapotranspiration guidelines
- **Penman-Monteith Equation**: Reference evapotranspiration calculation
- **CropWAT Methodology**: Crop water requirements and irrigation planning

## 🔧 Konfigürasyon

### API Anahtarları
`.env` dosyası oluşturun:
```env
OPENWEATHER_API_KEY=your-api-key-here
SECRET_KEY=your-secret-key
```

### Varsayılan Değerler
- **Konum**: Ankara (39.9334, 32.8597)
- **Su Maliyeti**: 2.5 TL/m³
- **Sistem Verimi**: %85 (Damla sulama)

## 🎯 Gelecek Özellikler
- [ ] PostgreSQL veritabanı entegrasyonu
- [ ] Kullanıcı hesapları ve geçmiş kayıtlar
- [ ] PDF rapor çıktısı
- [ ] Mobil uygulama
- [ ] IoT sensör entegrasyonu
- [ ] Makine öğrenmesi modelleri

## 🤝 Katkıda Bulunma
1. Projeyi fork edin
2. Feature branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişiklikleri commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'i push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📞 İletişim
Bu proje TAGEM suET metodolojisi referans alınarak geliştirilmiştir. Tarımsal araştırmalar ve sulama optimizasyonu konularında teknik destek sağlanmaktadır.

---
💧 **DSI Sulama AI** - Akıllı Tarım için Geliştirilmiştir
