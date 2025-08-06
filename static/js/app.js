// DSI Sulama AI - JavaScript Uygulaması

// Şehir koordinatları - API Uyumlu Format
const CITY_COORDINATES = {
    'Ankara': { lat: 39.9334, lng: 32.8597 },
    'Istanbul': { lat: 41.0082, lng: 28.9784 },
    'Izmir': { lat: 38.4192, lng: 27.1287 },
    'Antalya': { lat: 36.8841, lng: 30.7056 },
    'Bursa': { lat: 40.1826, lng: 29.0665 },
    'Adana': { lat: 37.0000, lng: 35.3213 },
    'Gaziantep': { lat: 37.0662, lng: 37.3833 },
    'Konya': { lat: 37.8667, lng: 32.4833 },
    'Mersin': { lat: 36.8000, lng: 34.6333 },
    'Diyarbakir': { lat: 37.9144, lng: 40.2306 },
    'Kayseri': { lat: 38.7312, lng: 35.4787 },
    'Eskisehir': { lat: 39.7667, lng: 30.5256 },
    'Samsun': { lat: 41.2928, lng: 36.3313 },
    'Denizli': { lat: 37.7765, lng: 29.0864 },
    'Sanliurfa': { lat: 37.1591, lng: 38.7969 },
    'Trabzon': { lat: 41.0015, lng: 39.7178 },
    'Ordu': { lat: 40.9839, lng: 37.8764 },
    'Hatay': { lat: 36.4018, lng: 36.3498 },
    'Zonguldak': { lat: 41.4564, lng: 31.7987 },
    'Van': { lat: 38.4891, lng: 43.4089 },
    'Erzurum': { lat: 39.9000, lng: 41.2700 },
    'Kars': { lat: 40.6013, lng: 43.0975 },
    // Ek şehirler
    'Adiyaman': { lat: 37.7648, lng: 38.2786 },
    'Afyonkarahisar': { lat: 38.7507, lng: 30.5567 },
    'Agri': { lat: 39.7191, lng: 43.0503 },
    'Amasya': { lat: 40.6499, lng: 35.8353 },
    'Artvin': { lat: 41.1828, lng: 41.8183 },
    'Aydin': { lat: 37.8560, lng: 27.8416 },
    'Balikesir': { lat: 39.6484, lng: 27.8826 },
    'Bilecik': { lat: 40.1553, lng: 29.9833 },
    'Bingol': { lat: 38.8854, lng: 40.4986 },
    'Bitlis': { lat: 38.3938, lng: 42.1232 },
    'Bolu': { lat: 40.5760, lng: 31.5788 },
    'Burdur': { lat: 37.7200, lng: 30.2906 },
    'Canakkale': { lat: 40.1553, lng: 26.4142 },
    'Cankiri': { lat: 40.6013, lng: 33.6134 },
    'Corum': { lat: 40.5506, lng: 34.9556 },
    'Edirne': { lat: 41.6818, lng: 26.5623 },
    'Elazig': { lat: 38.6810, lng: 39.2264 },
    'Erzincan': { lat: 39.7500, lng: 39.5000 },
    'Giresun': { lat: 40.9128, lng: 38.3895 },
    'Gumushane': { lat: 40.4386, lng: 39.5086 },
    'Hakkari': { lat: 37.5744, lng: 43.7408 },
    'Isparta': { lat: 37.7648, lng: 30.5566 },
    'Kastamonu': { lat: 41.3887, lng: 33.7827 },
    'Kirklareli': { lat: 41.7333, lng: 27.2167 },
    'Kirsehir': { lat: 39.1425, lng: 34.1709 },
    'Kocaeli': { lat: 40.8533, lng: 29.8815 },
    'Kutahya': { lat: 39.4242, lng: 29.9833 },
    'Malatya': { lat: 38.3552, lng: 38.3095 },
    'Manisa': { lat: 38.6191, lng: 27.4289 },
    'Kahramanmaras': { lat: 37.5858, lng: 36.9371 },
    'Mardin': { lat: 37.3212, lng: 40.7245 },
    'Mugla': { lat: 37.2153, lng: 28.3636 },
    'Mus': { lat: 38.9462, lng: 41.7539 },
    'Nevsehir': { lat: 38.6939, lng: 34.6857 },
    'Nigde': { lat: 37.9667, lng: 34.6833 },
    'Rize': { lat: 41.0201, lng: 40.5234 },
    'Sakarya': { lat: 40.6940, lng: 30.4358 },
    'Siirt': { lat: 37.9333, lng: 41.9500 },
    'Sinop': { lat: 42.0231, lng: 35.1531 },
    'Sivas': { lat: 39.7477, lng: 37.0179 },
    'Tekirdag': { lat: 40.9833, lng: 27.5167 },
    'Tokat': { lat: 40.3167, lng: 36.5500 },
    'Tunceli': { lat: 39.1079, lng: 39.5401 },
    'Usak': { lat: 38.6823, lng: 29.4082 },
    'Yozgat': { lat: 39.8181, lng: 34.8147 },
    'Aksaray': { lat: 38.3687, lng: 34.0370 },
    'Bayburt': { lat: 40.2552, lng: 40.2249 },
    'Karaman': { lat: 37.1759, lng: 33.2287 },
    'Kirikkale': { lat: 39.8468, lng: 33.5153 },
    'Batman': { lat: 37.8812, lng: 41.1351 },
    'Sirnak': { lat: 37.5164, lng: 42.4611 },
    'Bartin': { lat: 41.5811, lng: 32.4610 },
    'Ardahan': { lat: 41.1105, lng: 42.7022 },
    'Igdir': { lat: 39.8880, lng: 44.0048 },
    'Yalova': { lat: 40.6500, lng: 29.2667 },
    'Karabuk': { lat: 41.2061, lng: 32.6204 },
    'Kilis': { lat: 36.7184, lng: 37.1212 },
    'Osmaniye': { lat: 37.2130, lng: 36.1763 },
    'Duzce': { lat: 40.8438, lng: 31.1565 }
};

class IrrigationApp {
    constructor() {
        this.sensorValues = {
            soil_moisture: 50,
            temperature: 25,
            humidity: 60,
            light_intensity: 70,
            wind_speed: 5
        };
        
        this.realTimeTimeout = null; // Gerçek zamanlı hesaplama için timeout
        this.autoCalculateEnabled = false; // Otomatik hesaplama durumu
        
        this.init();
    }
    
    init() {
        this.setupSliders();
        this.setupEventListeners();
        this.updateSensorDisplays();
        this.updateAutoCalcStatus(); // Başlangıç durumunu göster
        this.loadWeatherData();
        this.setupCitySelector();
    }
    
    setupSliders() {
        // Sensör sliderlarını ayarla
        Object.keys(this.sensorValues).forEach(sensorType => {
            const slider = document.getElementById(`${sensorType}_slider`);
            const display = document.getElementById(`${sensorType}_value`);
            
            if (slider && display) {
                slider.value = this.sensorValues[sensorType];
                display.textContent = this.formatSensorValue(sensorType, this.sensorValues[sensorType]);
                
                slider.addEventListener('input', (e) => {
                    const value = parseFloat(e.target.value);
                    this.sensorValues[sensorType] = value;
                    display.textContent = this.formatSensorValue(sensorType, value);
                    this.updateSensorStatus(sensorType, value);
                    
                    // Sensör değişikliği bildirimini göster
                    this.showSensorFeedback(sensorType, value);
                    
                    // Gerçek zamanlı hesaplama - sadece geçerli form verisi varsa
                    this.debounceRealTimeCalculation();
                });
            }
        });
    }
    
    // Gerçek zamanlı hesaplama için debounce
    debounceRealTimeCalculation() {
        // Sadece otomatik hesaplama etkinse çalış
        if (!this.autoCalculateEnabled) {
            return;
        }
        
        clearTimeout(this.realTimeTimeout);
        this.realTimeTimeout = setTimeout(() => {
            const form = document.getElementById('irrigationForm');
            if (form && this.isFormValid()) {
                console.log('🔄 Sensör değişikliği - otomatik hesaplama...');
                this.performDualCalculation();
            }
        }, 1000); // 1 saniye bekleme
    }
    
    // Form geçerliliğini kontrol et
    isFormValid() {
        const requiredFields = ['location', 'crop_type', 'planting_date', 'field_area'];
        const form = document.getElementById('irrigationForm');
        
        for (const field of requiredFields) {
            const element = form.querySelector(`[name="${field}"]`);
            if (!element || !element.value.trim()) {
                return false;
            }
        }
        return true;
    }
    
    // Otomatik hesaplama kurulumu
    setupAutoCalculation() {
        console.log('🤖 Otomatik hesaplama etkinleştirildi');
        
        // Form elementlerini izle
        const form = document.getElementById('irrigationForm');
        if (form) {
            const watchedInputs = form.querySelectorAll('input, select');
            watchedInputs.forEach(input => {
                input.addEventListener('change', () => {
                    if (this.autoCalculateEnabled && this.isFormValid()) {
                        console.log('📊 Form değişikliği algılandı - otomatik hesaplama...');
                        this.debounceRealTimeCalculation();
                    }
                });
            });
        }
    }
    
    setupEventListeners() {
        // Hesaplama butonu - Yeni dual calculation
        const calculateBtn = document.getElementById('calculateBtn');
        if (calculateBtn) {
            calculateBtn.addEventListener('click', () => this.performDualCalculation());
        }
        
        // Reset butonu
        const resetBtn = document.getElementById('resetBtn');
        if (resetBtn) {
            resetBtn.addEventListener('click', () => this.resetForm());
        }
        
        // Geçmiş butonu
        const historyBtn = document.getElementById('historyBtn');
        if (historyBtn) {
            historyBtn.addEventListener('click', () => this.toggleHistory());
        }
        
        // Geçmiş kontrol butonları
        this.setupHistoryEventListeners();
        
        // Bitki türü değişikliği
        const cropSelect = document.getElementById('crop_type');
        if (cropSelect) {
            cropSelect.addEventListener('change', () => this.updateCropInfo());
        }
        
        // Akış hızı değişikliği
        const flowRateInput = document.getElementById('flow_rate');
        if (flowRateInput) {
            flowRateInput.addEventListener('input', (e) => {
                const value = parseFloat(e.target.value) || 10;
                console.log(`🌊 Akış hızı güncellendi: ${value} L/s`);
                
                // Otomatik hesaplama açıksa hemen hesapla
                if (this.autoCalculateEnabled) {
                    this.debounceRealTimeCalculation();
                }
            });
        }
        
        // Gerçek zamanlı hesaplama (opsiyonel)
        const autoCalcCheckbox = document.getElementById('autoCalculate');
        if (autoCalcCheckbox) {
            autoCalcCheckbox.addEventListener('change', (e) => {
                this.autoCalculateEnabled = e.target.checked;
                this.updateAutoCalcStatus();
                
                if (this.autoCalculateEnabled) {
                    console.log('🤖 Otomatik hesaplama AÇILDI');
                    this.setupAutoCalculation();
                    this.showStatus('Otomatik hesaplama etkinleştirildi', 'success');
                } else {
                    console.log('❌ Otomatik hesaplama KAPANDI');
                    this.showStatus('Otomatik hesaplama devre dışı bırakıldı', 'info');
                }
            });
        }
    }
    
    // Otomatik hesaplama durumunu göster
    updateAutoCalcStatus() {
        const statusElement = document.getElementById('autoCalcStatus');
        if (statusElement) {
            if (this.autoCalculateEnabled) {
                statusElement.textContent = '✅ Açık';
                statusElement.style.color = '#27ae60';
            } else {
                statusElement.textContent = '❌ Kapalı';
                statusElement.style.color = '#e74c3c';
            }
        }
    }
    
    // Sensör değişikliği için feedback göster
    showSensorFeedback(sensorType, value) {
        const sensorNames = {
            soil_moisture: 'Toprak Nemi',
            temperature: 'Sıcaklık',
            humidity: 'Hava Nemi',
            light_intensity: 'Işık Şiddeti',
            wind_speed: 'Rüzgar Hızı'
        };
        
        const formattedValue = this.formatSensorValue(sensorType, value);
        const message = `${sensorNames[sensorType]}: ${formattedValue}`;
        
        // Mevcut notification'ı kaldır
        const existing = document.querySelector('.sensor-notification');
        if (existing) {
            existing.remove();
        }
        
        // Yeni notification oluştur
        const notification = document.createElement('div');
        notification.className = 'sensor-notification';
        if (this.autoCalculateEnabled) {
            notification.classList.add('auto-calc');
            notification.innerHTML = `📊 ${message} ${this.autoCalculateEnabled ? '(Otomatik hesaplanıyor...)' : ''}`;
        } else {
            notification.innerHTML = `📊 ${message}`;
        }
        
        document.body.appendChild(notification);
        
        // Animasyon ile göster
        setTimeout(() => notification.classList.add('show'), 10);
        
        // 2 saniye sonra kaldır
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => notification.remove(), 300);
        }, 2000);
    }
    
    setupCitySelector() {
        const citySelect = document.getElementById('city_select');
        if (citySelect) {
            citySelect.addEventListener('change', (e) => {
                const selectedCity = e.target.value;
                if (selectedCity && CITY_COORDINATES[selectedCity]) {
                    const coords = CITY_COORDINATES[selectedCity];
                    const latInput = document.getElementById('latitude');
                    const lngInput = document.getElementById('longitude');
                    
                    if (latInput && lngInput) {
                        latInput.value = coords.lat;
                        lngInput.value = coords.lng;
                        console.log(`Şehir seçildi: ${selectedCity} - Koordinatlar: ${coords.lat}, ${coords.lng}`);
                        
                        // Hava durumu verilerini güncelle
                        this.loadWeatherData();
                    }
                }
            });
        }
    }
    
    formatSensorValue(sensorType, value) {
        const units = {
            soil_moisture: '%',
            temperature: '°C',
            humidity: '%',
            light_intensity: '%',
            wind_speed: 'km/h'
        };
        
        return `${Math.round(value)}${units[sensorType] || ''}`;
    }
    
    updateSensorStatus(sensorType, value) {
        const statusElement = document.getElementById(`${sensorType}_status`);
        if (!statusElement) return;
        
        let status = 'optimal';
        
        // Durum belirleme kuralları
        switch (sensorType) {
            case 'soil_moisture':
                if (value < 30 || value > 80) status = 'critical';
                else if (value < 50 || value > 70) status = 'acceptable';
                break;
            case 'temperature':
                if (value < 5 || value > 40) status = 'critical';
                else if (value < 15 || value > 35) status = 'acceptable';
                break;
            case 'humidity':
                if (value < 20 || value > 90) status = 'critical';
                else if (value < 40 || value > 80) status = 'acceptable';
                break;
        }
        
        statusElement.className = `status-indicator status-${status}`;
    }
    
    // Yeni İkili Hesaplama Fonksiyonu
    async performDualCalculation() {
        console.log('🔄 Hesaplama başlatılıyor...');
        this.showStatus('Sulama ihtiyacı hesaplanıyor...', 'info');
        
        // Form verilerini al
        const form = document.getElementById('irrigationForm');
        if (!form) {
            console.error('❌ Form bulunamadı!');
            this.showStatus('Form bulunamadı!', 'error');
            return;
        }
        
        const formData = new FormData(form);
        
        // Sensör verilerini özel olarak ekle (emin olmak için)
        Object.keys(this.sensorValues).forEach(sensorType => {
            const slider = document.getElementById(`${sensorType}_slider`);
            if (slider) {
                formData.set(sensorType, slider.value);
                console.log(`🎛️ Sensör ${sensorType}: ${slider.value}`);
            }
        });
        
        // Form verilerini kontrol et
        console.log('📝 Form verileri:');
        for (let [key, value] of formData.entries()) {
            console.log(`  ${key}: ${value}`);
        }
        
        try {
            console.log('🌐 API çağrısı yapılıyor...');
            const response = await fetch('/compare_calculations', {
                method: 'POST',
                body: formData
            });
            
            console.log(`📡 Response status: ${response.status}`);
            
            if (response.ok) {
                const data = await response.json();
                console.log('✅ Veri alındı:', data);
                this.displayDualResults(data);
                this.showStatus('Hesaplama tamamlandı', 'success');
            } else {
                const errorText = await response.text();
                console.error('❌ API hatası:', response.status, errorText);
                throw new Error(`API hatası: ${response.status}`);
            }
        } catch (error) {
            console.error('❌ Network hatası:', error);
            this.showStatus('Hesaplama sırasında hata oluştu: ' + error.message, 'error');
        }
    }
    
    // İkili Sonuçları Göster
    displayDualResults(data) {
        console.log('🎯 displayDualResults çağrıldı:', data);
        
        const resultsSection = document.getElementById('results');
        if (!resultsSection) {
            console.error('❌ results section bulunamadı!');
            return;
        }
        
        // Veri kontrolü
        if (!data || !data.api_results || !data.manual_results) {
            console.error('❌ Geçersiz veri yapısı:', data);
            this.showStatus('Veri formatında hata var!', 'error');
            return;
        }
        
        console.log('✅ Veri yapısı geçerli, display başlatılıyor...');
        
        // API sonuçları
        const apiResults = document.getElementById('api_results');
        if (!apiResults) {
            console.error('❌ api_results element bulunamadı!');
            return;
        }
        
        console.log('📱 API sonuçları güncelleniyor...', data.api_results);
        
        try {
            apiResults.innerHTML = `
                <div class="result-card">
                    <div class="result-title">🌤️ Hava Durumu Verisi</div>
                    <div class="result-value">${data.api_results.weather_info || 'N/A'}</div>
                </div>
                <div class="result-card">
                    <div class="result-title">💧 ET0 (Buharlaşma)</div>
                    <div class="result-value">${data.api_results.et0 || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card">
                    <div class="result-title">🌱 ETc (Bitki Su İhtiyacı)</div>
                    <div class="result-value">${data.api_results.etc || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card">
                    <div class="result-title">🚰 Sulama Gereksinimi</div>
                    <div class="result-value">${data.api_results.irrigation_need || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card highlight">
                    <div class="result-title">⏰ Önerilen Sulama Süresi</div>
                    <div class="result-value main-result">${data.api_results.irrigation_time || 'N/A'} dakika</div>
                </div>
            `;
            console.log('✅ API results HTML güncellendi');
        } catch (error) {
            console.error('❌ API results HTML güncellenirken hata:', error);
        }
        
        // Manuel sonuçları
        const manualResults = document.getElementById('manual_results');
        if (!manualResults) {
            console.error('❌ manual_results element bulunamadı!');
            return;
        }
        
        console.log('📱 Manuel sonuçları güncelleniyor...', data.manual_results);
        
        try {
            manualResults.innerHTML = `
                <div class="result-card">
                    <div class="result-title">🌤️ Hava Durumu Verisi</div>
                    <div class="result-value">${data.manual_results.weather_info || 'N/A'}</div>
                </div>
                <div class="result-card">
                    <div class="result-title">💧 ET0 (Buharlaşma)</div>
                    <div class="result-value">${data.manual_results.et0 || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card">
                    <div class="result-title">🌱 ETc (Bitki Su İhtiyacı)</div>
                    <div class="result-value">${data.manual_results.etc || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card">
                    <div class="result-title">🚰 Sulama Gereksinimi</div>
                    <div class="result-value">${data.manual_results.irrigation_need || 'N/A'} mm/gün</div>
                </div>
                <div class="result-card highlight">
                    <div class="result-title">⏰ Önerilen Sulama Süresi</div>
                    <div class="result-value main-result">${data.manual_results.irrigation_time || 'N/A'} dakika</div>
                </div>
            `;
            console.log('✅ Manual results HTML güncellendi');
        } catch (error) {
            console.error('❌ Manual results HTML güncellenirken hata:', error);
        }
        
        // Karşılaştırma özeti
        const comparisonSummary = document.getElementById('comparison_summary');
        if (comparisonSummary) {
            try {
                const apiTime = parseFloat(data.api_results.irrigation_time) || 0;
                const manualTime = parseFloat(data.manual_results.irrigation_time) || 0;
                
                const diffPercent = manualTime > 0 ? ((apiTime - manualTime) / manualTime * 100).toFixed(1) : 0;
                const diffClass = Math.abs(diffPercent) < 5 ? 'neutral' : (diffPercent > 0 ? 'positive' : 'negative');
                
                comparisonSummary.innerHTML = `
                    <h4>📊 Karşılaştırma Özeti</h4>
                    <div class="summary-card">
                        <p><strong>Sulama Süresi Farkı:</strong> 
                            <span class="comparison-diff ${diffClass}">${diffPercent}%</span>
                        </p>
                        <p><strong>Öneri:</strong> ${this.generateRecommendation(data, diffPercent)}</p>
                        <p><strong>Veri Kalitesi:</strong> ${data.data_quality_info || 'API verisi mevcut ve güncel'}</p>
                    </div>
                `;
                console.log('✅ Comparison summary güncellendi');
            } catch (error) {
                console.error('❌ Comparison summary güncellenirken hata:', error);
            }
        }
        
        // Sonuçlar bölümünü göster
        resultsSection.style.display = 'block';
        console.log('✅ Results section görünür yapıldı');
        
        // Yumuşak geçiş
        setTimeout(() => {
            resultsSection.scrollIntoView({ behavior: 'smooth' });
        }, 100);
        
        console.log('🎉 displayDualResults tamamlandı!');
    }
    
    // Öneri oluşturma
    generateRecommendation(data, diffPercent) {
        if (Math.abs(diffPercent) < 5) {
            return "🟢 API ve manuel sensör verileri tutarlı. Her iki yöntem de güvenilir.";
        } else if (diffPercent > 10) {
            return "🔴 API verisi daha yüksek sulama önerisi veriyor. Hava koşulları manuel sensörlerden farklı olabilir.";
        } else if (diffPercent < -10) {
            return "🟡 Manuel sensörler daha yüksek sulama önerisi veriyor. Yerel mikro iklim koşullarını kontrol edin.";
        } else {
            return "🟡 Orta düzeyde fark var. Her iki veriyi de değerlendirerek karar verin.";
        }
    }
    
    // Status mesajı göster (class method)
    showStatus(message, type = 'info') {
        showStatus(message, type); // Global fonksiyonu çağır
    }
    
    updateSensorDisplays() {
        Object.keys(this.sensorValues).forEach(sensorType => {
            const display = document.getElementById(`${sensorType}_value`);
            if (display) {
                display.textContent = this.formatSensorValue(sensorType, this.sensorValues[sensorType]);
                this.updateSensorStatus(sensorType, this.sensorValues[sensorType]);
            }
        });
    }
    
    async loadWeatherData() {
        try {
            const latitude = document.getElementById('latitude')?.value || 39.9334;
            const longitude = document.getElementById('longitude')?.value || 32.8597;
            
            const response = await fetch('/api/weather', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    latitude: parseFloat(latitude),
                    longitude: parseFloat(longitude)
                })
            });
            
            if (response.ok) {
                const weatherData = await response.json();
                this.displayWeatherWidget(weatherData);
            }
        } catch (error) {
            console.log('Hava durumu verisi yüklenemedi:', error);
        }
    }
    
    displayWeatherWidget(weatherData) {
        const weatherWidget = document.getElementById('weatherWidget');
        if (!weatherWidget) return;
        
        const temp = Math.round(weatherData.temperature);
        const desc = weatherData.description;
        const humidity = Math.round(weatherData.humidity);
        const wind = Math.round(weatherData.wind_speed);
        
        weatherWidget.innerHTML = `
            <div class="weather-icon">🌤️</div>
            <div class="weather-temp">${temp}°C</div>
            <div class="weather-desc">${desc}</div>
            <div style="font-size: 0.8em; margin-top: 10px;">
                💧 Nem: ${humidity}% | 💨 Rüzgar: ${wind} km/h
            </div>
        `;
        
        // Hava durumu verilerini sensör değerlerine yansıt
        this.updateSensorFromWeather(weatherData);
    }
    
    updateSensorFromWeather(weatherData) {
        // Hava durumu verilerini sensör değerlerine aktar
        const tempSlider = document.getElementById('temperature_slider');
        const humiditySlider = document.getElementById('humidity_slider');
        const windSlider = document.getElementById('wind_speed_slider');
        
        if (tempSlider) {
            tempSlider.value = weatherData.temperature;
            this.sensorValues.temperature = weatherData.temperature;
        }
        
        if (humiditySlider) {
            humiditySlider.value = weatherData.humidity;
            this.sensorValues.humidity = weatherData.humidity;
        }
        
        if (windSlider) {
            windSlider.value = weatherData.wind_speed;
            this.sensorValues.wind_speed = weatherData.wind_speed;
        }
        
        this.updateSensorDisplays();
    }
    
    async calculateIrrigation() {
        const loading = document.getElementById('loading');
        const resultsSection = document.getElementById('results');
        
        // Loading göster
        if (loading) loading.classList.add('active');
        if (resultsSection) resultsSection.classList.remove('active');
        
        try {
            // Form verilerini topla
            const formData = this.collectFormData();
            
            console.log('Gönderilen veri:', formData); // Debug için
            
            // API çağrısı
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });
            
            console.log('API Response Status:', response.status); // Debug için
            
            if (response.ok) {
                const result = await response.json();
                console.log('Sonuç:', result); // Debug için
                this.displayResults(result);
            } else {
                const errorData = await response.json();
                console.error('API Hatası:', errorData);
                throw new Error(errorData.error || 'Hesaplama hatası');
            }
        } catch (error) {
            console.error('Hesaplama hatası:', error);
            this.showError(`Hesaplama sırasında hata oluştu: ${error.message}`);
        } finally {
            // Loading gizle
            if (loading) loading.classList.remove('active');
        }
    }
    
    collectFormData() {
        // Varsayılan tarih hesaplama
        const defaultDate = new Date();
        defaultDate.setMonth(defaultDate.getMonth() - 3); // 3 ay önce
        
        const plantingDateElement = document.getElementById('planting_date');
        const plantingDate = plantingDateElement?.value || defaultDate.toISOString().split('T')[0];
        
        const formData = {
            user_info: {
                name: document.getElementById('user_name')?.value || 'Kullanıcı',
                field_area: parseFloat(document.getElementById('field_area')?.value) || 1000,
                latitude: parseFloat(document.getElementById('latitude')?.value) || 39.9334,
                longitude: parseFloat(document.getElementById('longitude')?.value) || 32.8597
            },
            crop_info: {
                crop_type: document.getElementById('crop_type')?.value || 'wheat',
                growth_stage: document.getElementById('growth_stage')?.value || 'mid_season',
                planting_date: plantingDate
            },
            irrigation_system: {
                type: document.getElementById('irrigation_type')?.value || 'drip',
                flow_rate: parseFloat(document.getElementById('flow_rate')?.value) || 10,
                efficiency: parseFloat(document.getElementById('efficiency')?.value) || 85
            },
            sensor_data: this.sensorValues
        };
        
        // Veri doğrulama
        if (formData.user_info.field_area <= 0) {
            throw new Error('Geçerli bir tarla alanı girin');
        }
        
        if (formData.irrigation_system.flow_rate <= 0) {
            throw new Error('Geçerli bir akış hızı girin');
        }
        
        return formData;
    }
    
    displayResults(result) {
        const resultsSection = document.getElementById('results');
        if (!resultsSection) return;
        
        // Hava durumu bilgisi göster
        this.displayWeatherInfo(result.weather_data);
        
        // Su ihtiyacı
        this.updateResultValue('daily_water_need', result.water_requirement.daily_water_need_liters, 'L/gün');
        this.updateResultValue('water_volume', result.water_requirement.water_need_m3, 'm³/gün');
        this.updateResultValue('weekly_volume', result.water_requirement.weekly_water_need_m3, 'm³/hafta');
        
        // Sulama programı
        if (result.irrigation_schedule) {
            this.updateResultValue('irrigation_duration', result.irrigation_schedule.duration_hours, 'saat');
            this.updateResultValue('sessions_per_day', result.irrigation_schedule.sessions_per_day, 'seans/gün');
        }
        
        // Maliyet bilgileri
        if (result.cost_analysis) {
            this.updateResultValue('daily_cost', result.cost_analysis.daily_cost_tl, 'TL/gün');
            this.updateResultValue('monthly_cost', result.cost_analysis.monthly_cost_tl, 'TL/ay');
        }
        
        // Öneriler
        this.displayRecommendations(result.recommendations || []);
        
        // Sonuçları göster
        resultsSection.classList.add('active');
        
        // Sonuçlara scroll
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }
    
    displayWeatherInfo(weatherData) {
        if (!weatherData) return;
        
        const weatherContainer = document.getElementById('weather_info');
        if (!weatherContainer) return;
        
        const sourceIcon = weatherData.source === 'estimated' ? '📍' : '🌐';
        const sourceText = weatherData.source === 'estimated' ? 'Tahmini' : 'API';
        const sourceColor = weatherData.source === 'estimated' ? '#ff9800' : '#4caf50';
        
        // Sıcaklık emojisi
        let tempIcon = '🌡️';
        if (weatherData.temperature > 30) tempIcon = '🔥';
        else if (weatherData.temperature > 25) tempIcon = '☀️';
        else if (weatherData.temperature > 15) tempIcon = '🌤️';
        else if (weatherData.temperature > 5) tempIcon = '🌥️';
        else tempIcon = '🥶';
        
        // Nem emojisi
        let humidityIcon = '💧';
        if (weatherData.humidity > 80) humidityIcon = '💦';
        else if (weatherData.humidity > 60) humidityIcon = '💧';
        else if (weatherData.humidity < 30) humidityIcon = '🏜️';
        
        // Rüzgar emojisi
        let windIcon = '💨';
        if (weatherData.wind_speed > 20) windIcon = '🌪️';
        else if (weatherData.wind_speed > 15) windIcon = '💨';
        else if (weatherData.wind_speed < 5) windIcon = '🍃';
        
        weatherContainer.innerHTML = `
            <div class="weather-display">
                <h4>🌤️ Hava Durumu Bilgileri</h4>
                <div class="weather-grid">
                    <div class="weather-item">
                        <strong>${tempIcon} Sıcaklık</strong>
                        <div class="weather-value">${weatherData.temperature}°C</div>
                    </div>
                    <div class="weather-item">
                        <strong>${humidityIcon} Nem</strong>
                        <div class="weather-value">${weatherData.humidity}%</div>
                    </div>
                    <div class="weather-item">
                        <strong>${windIcon} Rüzgar</strong>
                        <div class="weather-value">${weatherData.wind_speed} km/h</div>
                    </div>
                    <div class="weather-item">
                        <strong>☀️ Radyasyon</strong>
                        <div class="weather-value">${weatherData.solar_radiation} MJ/m²</div>
                    </div>
                </div>
                <div class="weather-source">
                    <div class="weather-source-badge" style="background-color: ${sourceColor}20;">
                        ${sourceIcon} ${sourceText}
                    </div>
                    <div style="font-size: 0.8em;">
                        ${weatherData.description || ''} ${weatherData.location ? '• ' + weatherData.location : ''}
                    </div>
                </div>
            </div>
        `;
    }
    
    updateResultValue(elementId, value, unit = '') {
        const element = document.getElementById(elementId);
        if (element) {
            const formattedValue = typeof value === 'number' ? value.toLocaleString('tr-TR', { maximumFractionDigits: 2 }) : value;
            element.innerHTML = `<span class="result-value">${formattedValue}</span> <span class="result-unit">${unit}</span>`;
        }
    }
    
    displayRecommendations(recommendations) {
        const container = document.getElementById('recommendations');
        if (!container) return;
        
        if (recommendations.length === 0) {
            container.innerHTML = '<p>Henüz öneri bulunmuyor.</p>';
            return;
        }
        
        const html = `
            <h4>💡 Sulama Önerileri</h4>
            <ul>
                ${recommendations.map(rec => `<li>${rec}</li>`).join('')}
            </ul>
        `;
        
        container.innerHTML = html;
    }
    
    updateCropInfo() {
        const cropType = document.getElementById('crop_type')?.value;
        if (!cropType) return;
        
        // Bitki bilgilerini güncelle (AJAX ile sunucudan çek)
        fetch(`/api/crop-info/${cropType}`)
            .then(response => response.json())
            .then(data => {
                const infoElement = document.getElementById('crop_info');
                if (infoElement && data.crop_info) {
                    const info = data.crop_info;
                    infoElement.innerHTML = `
                        <strong>${info.name_tr}</strong><br>
                        <small>Optimal Sıcaklık: ${info.optimal_temp}°C | Optimal Nem: ${info.optimal_moisture}%</small>
                    `;
                }
            })
            .catch(error => console.log('Bitki bilgisi alınamadı:', error));
    }
    
    resetForm() {
        // Form değerlerini sıfırla
        document.querySelectorAll('input[type="text"], input[type="number"], input[type="date"]').forEach(input => {
            input.value = '';
        });
        
        document.querySelectorAll('select').forEach(select => {
            select.selectedIndex = 0;
        });
        
        // Sensör değerlerini varsayılana döndür
        this.sensorValues = {
            soil_moisture: 50,
            temperature: 25,
            humidity: 60,
            light_intensity: 70,
            wind_speed: 5
        };
        
        this.setupSliders();
        this.updateSensorDisplays();
        
        // Sonuçları gizle
        const resultsSection = document.getElementById('results');
        if (resultsSection) resultsSection.classList.remove('active');
    }
    
    setupAutoCalculation() {
        // Gerçek zamanlı hesaplama için throttle ekle
        let timeout;
        const inputs = document.querySelectorAll('input, select');
        
        inputs.forEach(input => {
            input.addEventListener('input', () => {
                if (!this.autoCalculateEnabled) return;
                
                clearTimeout(timeout);
                timeout = setTimeout(() => {
                    this.calculateIrrigation();
                }, 1000); // 1 saniye bekle
            });
        });
    }
    
    showError(message) {
        // Basit hata gösterimi
        const errorDiv = document.createElement('div');
        errorDiv.className = 'alert alert-error';
        errorDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: #e74c3c;
            color: white;
            padding: 15px 20px;
            border-radius: 8px;
            z-index: 1000;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        `;
        errorDiv.textContent = message;
        
        document.body.appendChild(errorDiv);
        
        setTimeout(() => {
            if (errorDiv.parentNode) {
                errorDiv.parentNode.removeChild(errorDiv);
            }
        }, 5000);
    }
}

// Uygulama başlatma
document.addEventListener('DOMContentLoaded', () => {
    window.irrigationApp = new IrrigationApp();
});

// Utility fonksiyonları
function formatNumber(num, decimals = 2) {
    return Number(num).toLocaleString('tr-TR', { 
        minimumFractionDigits: 0, 
        maximumFractionDigits: decimals 
    });
}

function getCurrentLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            (position) => {
                const lat = position.coords.latitude;
                const lng = position.coords.longitude;
                
                document.getElementById('latitude').value = lat.toFixed(6);
                document.getElementById('longitude').value = lng.toFixed(6);
                
                // Şehir seçicisini temizle
                const citySelect = document.getElementById('city_select');
                if (citySelect) {
                    citySelect.value = '';
                }
                
                // Hava durumu verilerini güncelle
                if (window.irrigationApp) {
                    window.irrigationApp.loadWeatherData();
                }
                
                alert(`GPS Konumu alındı:\nEnlem: ${lat.toFixed(6)}\nBoylam: ${lng.toFixed(6)}`);
            },
            (error) => {
                console.log('Konum alınamadı:', error);
                alert('GPS konumu alınamadı. Lütfen tarayıcı izinlerini kontrol edin veya manuel koordinat girin.');
            }
        );
    } else {
        alert('Bu tarayıcı GPS konumunu desteklemiyor.');
    }
}

function showLocationHelp() {
    const helpText = `🌍 KONUM BİLGİSİ YARDIMI

📍 Kolay Yöntemler:
1. Şehir seçiciyi kullanın (yukarıdaki dropdown)
2. "GPS Konumunu Al" butonuna tıklayın
3. Google Maps'ten koordinat kopyalayın

🗺️ Manuel Koordinat Bulma:
1. Google Maps'i açın
2. Tarlanızın konumuna tıklayın
3. Koordinatları kopyalayın (örnek: 39.9334, 32.8597)
4. İlk sayı = Enlem, İkinci sayı = Boylam

📱 Telefondan:
1. Google Maps uygulamasını açın
2. Konuma uzun basın
3. Alt kısımda koordinatlar görünür

⚠️ Önemli: Doğru konum, hava durumu ve sulama hesaplamaları için kritiktir!`;
    
    alert(helpText);
}

// Karşılaştırma butonu için event listener
document.addEventListener('DOMContentLoaded', function() {
    const compareBtn = document.getElementById('compareBtn');
    if (compareBtn) {
        compareBtn.addEventListener('click', performComparison);
    }
});

// API vs Manuel sensör karşılaştırması
async function performComparison() {
    showStatus('Karşılaştırma yapılıyor...', 'info');
    
    // Form verilerini al
    const formData = new FormData(document.getElementById('irrigationForm'));
    
    try {
        const response = await fetch('/compare_calculations', {
            method: 'POST',
            body: formData
        });
        
        if (response.ok) {
            const data = await response.json();
            displayComparisonResults(data);
            showStatus('Karşılaştırma tamamlandı', 'success');
        } else {
            throw new Error('Karşılaştırma başarısız');
        }
    } catch (error) {
        showStatus('Karşılaştırma sırasında hata oluştu', 'error');
        console.error('Karşılaştırma hatası:', error);
    }
}

// Karşılaştırma sonuçlarını göster
function displayComparisonResults(data) {
    const comparisonSection = document.querySelector('.comparison-section');
    if (!comparisonSection) return;
    
    // API sonuçları
    const apiResults = comparisonSection.querySelector('#api_results');
    apiResults.innerHTML = `
        <div class="comparison-item">
            <div class="label">Hava Durumu Verisi:</div>
            <div class="value">${data.api_results.weather_info}</div>
        </div>
        <div class="comparison-item">
            <div class="label">ET0 (Buharlaşma):</div>
            <div class="value">${data.api_results.et0} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">ETc (Bitki Su İhtiyacı):</div>
            <div class="value">${data.api_results.etc} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">Sulama Gereksinimi:</div>
            <div class="value">${data.api_results.irrigation_need} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">Önerilen Sulama Süresi:</div>
            <div class="value">${data.api_results.irrigation_time} dakika</div>
        </div>
    `;
    
    // Manuel sonuçları
    const manualResults = comparisonSection.querySelector('#manual_results');
    manualResults.innerHTML = `
        <div class="comparison-item">
            <div class="label">Hava Durumu Verisi:</div>
            <div class="value">${data.manual_results.weather_info}</div>
        </div>
        <div class="comparison-item">
            <div class="label">ET0 (Buharlaşma):</div>
            <div class="value">${data.manual_results.et0} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">ETc (Bitki Su İhtiyacı):</div>
            <div class="value">${data.manual_results.etc} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">Sulama Gereksinimi:</div>
            <div class="value">${data.manual_results.irrigation_need} mm/gün</div>
        </div>
        <div class="comparison-item">
            <div class="label">Önerilen Sulama Süresi:</div>
            <div class="value">${data.manual_results.irrigation_time} dakika</div>
        </div>
    `;
    
    // Karşılaştırma özeti
    const comparisonSummary = comparisonSection.querySelector('#comparison_summary');
    const diffPercent = ((data.api_results.irrigation_time - data.manual_results.irrigation_time) / data.manual_results.irrigation_time * 100).toFixed(1);
    const diffClass = Math.abs(diffPercent) < 5 ? 'neutral' : (diffPercent > 0 ? 'positive' : 'negative');
    
    comparisonSummary.innerHTML = `
        <h4>📊 Karşılaştırma Özeti</h4>
        <p><strong>Sulama Süresi Farkı:</strong> 
            <span class="comparison-diff ${diffClass}">${diffPercent}%</span>
        </p>
        <p><strong>Öneri:</strong> ${generateRecommendation(data, diffPercent)}</p>
        <p><strong>Veri Kalitesi:</strong> ${data.data_quality_info || 'API verisi mevcut ve güncel'}</p>
    `;
    
    // Karşılaştırma bölümünü göster
    comparisonSection.style.display = 'block';
}

// Öneri oluştur
function generateRecommendation(data, diffPercent) {
    if (Math.abs(diffPercent) < 5) {
        return "🟢 API ve manuel sensör verileri tutarlı. Her iki yöntem de güvenilir.";
    } else if (diffPercent > 10) {
        return "🔴 API verisi daha yüksek sulama önerisi veriyor. Hava koşulları manuel sensörlerden farklı olabilir.";
    } else if (diffPercent < -10) {
        return "🟡 Manuel sensörler daha yüksek sulama önerisi veriyor. Yerel mikro iklim koşullarını kontrol edin.";
    } else {
        return "🟡 Orta düzeyde fark var. Her iki veriyi de değerlendirerek karar verin.";
    }
}

// Status mesajı göster (global fonksiyon)
function showStatus(message, type = 'info') {
    const statusEl = document.getElementById('status') || createStatusElement();
    statusEl.textContent = message;
    statusEl.className = `status-message status-${type}`;
    statusEl.style.display = 'block';
    
    // Renk ayarı
    const colors = {
        info: '#3498db',
        success: '#27ae60',
        error: '#e74c3c',
        warning: '#f39c12'
    };
    statusEl.style.backgroundColor = colors[type] || colors.info;
    
    // Otomatik gizle
    if (type === 'success' || type === 'error') {
        setTimeout(() => {
            statusEl.style.display = 'none';
        }, 5000);
    }
}

function createStatusElement() {
    const statusEl = document.createElement('div');
    statusEl.id = 'status';
    statusEl.className = 'status-message';
    statusEl.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 12px 20px;
        border-radius: 8px;
        z-index: 1000;
        font-weight: 600;
        color: white;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        display: none;
    `;
    document.body.appendChild(statusEl);
    return statusEl;
}

// Şehir-toprak eşleştirme verileri
const CITY_SOIL_TYPES = {
    // Akdeniz Bölgesi
    'adana': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
    'antalya': ['akdeniz_kirmiisi', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
    'mersin': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'siltli_tinli'],
    'hatay': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'killi_tinli'],
    'isparta': ['kirecsiz_kahverengi', 'tinli', 'kestane', 'siltli_tinli'],
    'burdur': ['kirecsiz_kahverengi', 'tinli', 'kestane', 'kumlu_tinli'],
    'kahramanmaras': ['akdeniz_kirmiisi', 'tinli', 'killi_tinli', 'kestane'],
    'osmaniye': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
    
    // Karadeniz Bölgesi
    'samsun': ['cernozem', 'alluviyal', 'kahverengi_orman', 'tinli'],
    'trabzon': ['kahverengi_orman', 'cernozem', 'tinli', 'siltli_tinli'],
    'ordu': ['kahverengi_orman', 'cernozem', 'tinli', 'killi_tinli'],
    'giresun': ['kahverengi_orman', 'cernozem', 'tinli', 'siltli_tinli'],
    'rize': ['kahverengi_orman', 'organik', 'turba_tinli', 'siltli_tinli'],
    'artvin': ['kahverengi_orman', 'yuksek_dag', 'organik', 'siltli_tinli'],
    'amasya': ['cernozem', 'tinli', 'killi_tinli', 'alluviyal'],
    'tokat': ['cernozem', 'tinli', 'kestane', 'siltli_tinli'],
    'sinop': ['kahverengi_orman', 'cernozem', 'tinli', 'kumlu_tinli'],
    'kastamonu': ['kahverengi_orman', 'tinli', 'kestane', 'killi_tinli'],
    'corum': ['cernozem', 'tinli', 'kestane', 'siltli_tinli'],
    'zonguldak': ['kahverengi_orman', 'killi', 'tinli', 'killi_tinli'],
    'bartin': ['kahverengi_orman', 'cernozem', 'tinli', 'siltli_tinli'],
    'karabuk': ['kahverengi_orman', 'tinli', 'killi_tinli', 'cernozem'],
    'bolu': ['kahverengi_orman', 'tinli', 'killi_tinli', 'cernozem'],
    'duzce': ['kahverengi_orman', 'alluviyal', 'tinli', 'siltli_tinli'],
    'gumushane': ['yuksek_dag', 'kahverengi_orman', 'tinli', 'killi_tinli'],
    'bayburt': ['yuksek_dag', 'kahverengi_orman', 'tinli', 'siltli_tinli'],
    
    // İç Anadolu
    'ankara': ['kestane', 'tinli', 'step', 'siltli_tinli'],
    'konya': ['kestane', 'step', 'tinli', 'kirec_topraklari'],
    'kayseri': ['volkanik', 'kestane', 'tinli', 'siltli_tinli'],
    'eskisehir': ['kestane', 'tinli', 'step', 'kumlu_tinli'],
    'afyonkarahisar': ['kestane', 'step', 'tinli', 'siltli_tinli'],
    'kirsehir': ['kestane', 'step', 'tinli', 'kumlu_tinli'],
    'nevsehir': ['volkanik', 'kestane', 'tinli', 'siltli_tinli'],
    'nigde': ['volkanik', 'kestane', 'tinli', 'kumlu_tinli'],
    'aksaray': ['kestane', 'step', 'tinli', 'siltli_tinli'],
    'karaman': ['kestane', 'step', 'tinli', 'kirec_topraklari'],
    'yozgat': ['kestane', 'tinli', 'step', 'siltli_tinli'],
    'kirikkale': ['kestane', 'tinli', 'step', 'kumlu_tinli'],
    'cankiri': ['kahverengi_orman', 'kestane', 'tinli', 'killi_tinli'],
    'sivas': ['kestane', 'step', 'tinli', 'yuksek_dag'],
    
    // Ege Bölgesi
    'izmir': ['akdeniz_kirmiisi', 'alluviyal', 'tinli', 'kumlu_tinli'],
    'manisa': ['akdeniz_kirmiisi', 'alluviyal', 'tinli', 'siltli_tinli'],
    'aydin': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
    'denizli': ['kirecsiz_kahverengi', 'tinli', 'alluviyal', 'siltli_tinli'],
    'mugla': ['akdeniz_kirmiisi', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
    'balikesir': ['alluviyal', 'tinli', 'kestane', 'siltli_tinli'],
    'canakkale': ['alluviyal', 'tinli', 'kestane', 'kumlu_tinli'],
    'kutahya': ['kestane', 'tinli', 'kirecsiz_kahverengi', 'siltli_tinli'],
    'usak': ['kestane', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
    
    // Marmara Bölgesi
    'istanbul': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
    'bursa': ['cernozem', 'alluviyal', 'tinli', 'siltli_tinli'],
    'kocaeli': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
    'sakarya': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
    'tekirdag': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
    'edirne': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
    'kirklareli': ['cernozem', 'tinli', 'killi_tinli', 'alluviyal'],
    'bilecik': ['cernozem', 'tinli', 'killi_tinli', 'kestane'],
    'yalova': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
    
    // Doğu Anadolu
    'erzurum': ['yuksek_dag', 'kestane', 'tinli', 'siltli_tinli'],
    'kars': ['yuksek_dag', 'cernozem', 'tinli', 'killi_tinli'],
    'agri': ['yuksek_dag', 'volkanik', 'tinli', 'siltli_tinli'],
    'erzincan': ['alluviyal', 'yuksek_dag', 'tinli', 'siltli_tinli'],
    'tunceli': ['yuksek_dag', 'tinli', 'kolluval', 'siltli_tinli'],
    'elazig': ['kestane', 'tinli', 'alluviyal', 'siltli_tinli'],
    'malatya': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
    'bingol': ['yuksek_dag', 'tinli', 'kestane', 'killi_tinli'],
    'mus': ['yuksek_dag', 'alluviyal', 'tinli', 'siltli_tinli'],
    'bitlis': ['yuksek_dag', 'volkanik', 'tinli', 'killi_tinli'],
    'van': ['yuksek_dag', 'volkanik', 'tinli', 'siltli_tinli'],
    'hakkari': ['yuksek_dag', 'tinli', 'kolluval', 'killi_tinli'],
    'igdir': ['alluviyal', 'yuksek_dag', 'tinli', 'siltli_tinli'],
    'ardahan': ['yuksek_dag', 'cernozem', 'tinli', 'killi_tinli'],
    
    // Güneydoğu Anadolu
    'diyarbakir': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
    'sanliurfa': ['kestane', 'alluviyal', 'tinli', 'kirec_topraklari'],
    'gaziantep': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
    'adiyaman': ['kestane', 'alluviyal', 'tinli', 'killi_tinli'],
    'mardin': ['kestane', 'kirec_topraklari', 'tinli', 'step'],
    'batman': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
    'siirt': ['kestane', 'tinli', 'kolluval', 'killi_tinli'],
    'sirnak': ['kestane', 'kirec_topraklari', 'tinli', 'step'],
    'kilis': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli']
};

// Toprak tipi görünen adları
const SOIL_TYPE_LABELS = {
    'tinli': 'Tınlı Toprak (İdeal tarım)',
    'killi': 'Killi Toprak (Ağır toprak)',
    'kumlu': 'Kumlu Toprak (Hafif toprak)',
    'siltli': 'Siltli Toprak (Orta ağır)',
    'alluviyal': 'Alüvyal Topraklar (Akarsu ağızları)',
    'cernozem': 'Çernozem (Karadeniz bölgesi)',
    'kestane': 'Kestane Rengi Topraklar (İç Anadolu)',
    'akdeniz_kirmiisi': 'Akdeniz Kırmızısı (Güney sahil)',
    'kahverengi_orman': 'Kahverengi Orman Toprakları',
    'kolluval': 'Kolüvyal Topraklar (Yamaç etek)',
    'hidromorf': 'Hidromorf Topraklar (Sulak alan)',
    'regosol': 'Regosol (Genç toprak)',
    'rendzina': 'Rendzina (Kireçli ana materyal)',
    'solonetz': 'Solonetz (Tuzlu-alkali)',
    'soloncak': 'Solonçak (Tuzlu toprak)',
    'vertisol': 'Vertisol (Şişme-büzülme)',
    'organik': 'Organik Topraklar (Turba)',
    'volkanik': 'Volkanik Topraklar (Andosol)',
    'kirecsiz_kahverengi': 'Kireçsiz Kahverengi',
    'kirec_topraklari': 'Kireç Toprakları',
    'step': 'Step Toprakları',
    'yuksek_dag': 'Yüksek Dağ Toprakları',
    'kumlu_tinli': 'Kumlu Tınlı Toprak',
    'killi_tinli': 'Killi Tınlı Toprak',
    'siltli_tinli': 'Siltli Tınlı Toprak',
    'kumlu_killi': 'Kumlu Killi Toprak',
    'siltli_killi': 'Siltli Killi Toprak',
    'turba_tinli': 'Turba Tınlı Toprak'
};

// Şehir seçimi olduğunda toprak tiplerini yeniden sırala
function updateSoilTypeOptions() {
    const citySelect = document.getElementById('city_select');
    const soilTypeSelect = document.getElementById('soil_type');
    
    if (!citySelect || !soilTypeSelect) return;
    
    const selectedCity = citySelect.value;
    
    // Mevcut seçimi sakla
    const currentSelection = soilTypeSelect.value;
    
    // Şehir seçilmemişse veya şehir listede yoksa varsayılan toprak listesini yükle
    if (!selectedCity || !CITY_SOIL_TYPES[selectedCity]) {
        loadDefaultSoilTypes();
        if (currentSelection) {
            soilTypeSelect.value = currentSelection;
        }
        return;
    }
    
    // Seçili şehrin toprak tiplerini al
    const citySoilTypes = CITY_SOIL_TYPES[selectedCity];
    
    // Select'i tamamen temizle
    soilTypeSelect.innerHTML = '';
    
    // 1. Öncelikli topraklar grubu
    const priorityGroup = document.createElement('optgroup');
    priorityGroup.label = '🌟 Bu Bölgede Yaygın Topraklar';
    
    citySoilTypes.forEach(soilType => {
        const label = SOIL_TYPE_LABELS[soilType];
        if (label) {
            const option = document.createElement('option');
            option.value = soilType;
            option.textContent = `🌟 ${label}`;
            priorityGroup.appendChild(option);
        }
    });
    
    soilTypeSelect.appendChild(priorityGroup);
    
    // 2. Ana toprak grupları
    const mainGroup = document.createElement('optgroup');
    mainGroup.label = '🏜️ Ana Toprak Grupları';
    
    const mainSoils = [
        { value: 'tınlı', text: 'Tınlı Toprak (İdeal tarım)' },
        { value: 'killi', text: 'Killi Toprak (Ağır toprak)' },
        { value: 'kumlu', text: 'Kumlu Toprak (Hafif toprak)' },
        { value: 'siltli', text: 'Siltli Toprak (Orta ağır)' }
    ];
    
    mainSoils.forEach(soil => {
        if (!citySoilTypes.includes(soil.value)) {
            const option = document.createElement('option');
            option.value = soil.value;
            option.textContent = soil.text;
            mainGroup.appendChild(option);
        }
    });
    
    if (mainGroup.children.length > 0) {
        soilTypeSelect.appendChild(mainGroup);
    }
    
    // 3. Türkiye'nin toprak tipleri
    const turkeyGroup = document.createElement('optgroup');
    turkeyGroup.label = '� Türkiye\'nin Toprak Tipleri';
    
    const turkeySoils = [
        { value: 'alluviyal', text: 'Alüvyal Topraklar (Akarsu ağızları)' },
        { value: 'cernozem', text: 'Çernozem (Karadeniz bölgesi)' },
        { value: 'kestane', text: 'Kestane Rengi Topraklar (İç Anadolu)' },
        { value: 'akdeniz_kirmiisi', text: 'Akdeniz Kırmızısı (Güney sahil)' },
        { value: 'kahverengi_orman', text: 'Kahverengi Orman Toprakları' },
        { value: 'kolluval', text: 'Kolüvyal Topraklar (Yamaç etek)' },
        { value: 'hidromorf', text: 'Hidromorf Topraklar (Sulak alan)' },
        { value: 'regosol', text: 'Regosol (Genç toprak)' },
        { value: 'rendzina', text: 'Rendzina (Kireçli ana materyal)' },
        { value: 'solonetz', text: 'Solonetz (Tuzlu-alkali)' },
        { value: 'soloncak', text: 'Solonçak (Tuzlu toprak)' },
        { value: 'vertisol', text: 'Vertisol (Şişme-büzülme)' }
    ];
    
    turkeySoils.forEach(soil => {
        if (!citySoilTypes.includes(soil.value)) {
            const option = document.createElement('option');
            option.value = soil.value;
            option.textContent = soil.text;
            turkeyGroup.appendChild(option);
        }
    });
    
    if (turkeyGroup.children.length > 0) {
        soilTypeSelect.appendChild(turkeyGroup);
    }
    
    // 4. Özel durumlar
    const specialGroup = document.createElement('optgroup');
    specialGroup.label = '🏔️ Özel Durumlar';
    
    const specialSoils = [
        { value: 'organik', text: 'Organik Topraklar (Turba)' },
        { value: 'volkanik', text: 'Volkanik Topraklar (Andosol)' },
        { value: 'kirecsiz_kahverengi', text: 'Kireçsiz Kahverengi' },
        { value: 'kirec_topraklari', text: 'Kireç Toprakları' },
        { value: 'step', text: 'Step Toprakları' },
        { value: 'yuksek_dag', text: 'Yüksek Dağ Toprakları' }
    ];
    
    specialSoils.forEach(soil => {
        if (!citySoilTypes.includes(soil.value)) {
            const option = document.createElement('option');
            option.value = soil.value;
            option.textContent = soil.text;
            specialGroup.appendChild(option);
        }
    });
    
    if (specialGroup.children.length > 0) {
        soilTypeSelect.appendChild(specialGroup);
    }
    
    // 5. Karışım topraklar
    const mixedGroup = document.createElement('optgroup');
    mixedGroup.label = '🌾 Karışım Topraklar';
    
    const mixedSoils = [
        { value: 'kumlu_tinli', text: 'Kumlu Tınlı Toprak' },
        { value: 'killi_tinli', text: 'Killi Tınlı Toprak' },
        { value: 'siltli_tinli', text: 'Siltli Tınlı Toprak' },
        { value: 'kumlu_killi', text: 'Kumlu Killi Toprak' },
        { value: 'siltli_killi', text: 'Siltli Killi Toprak' },
        { value: 'turba_tinli', text: 'Turba Tınlı Toprak' }
    ];
    
    mixedSoils.forEach(soil => {
        if (!citySoilTypes.includes(soil.value)) {
            const option = document.createElement('option');
            option.value = soil.value;
            option.textContent = soil.text;
            mixedGroup.appendChild(option);
        }
    });
    
    if (mixedGroup.children.length > 0) {
        soilTypeSelect.appendChild(mixedGroup);
    }
    
    // Seçimi geri yükle
    if (currentSelection) {
        soilTypeSelect.value = currentSelection;
    }
    
    // Görsel feedback
    showStatusMessage(`🌍 ${selectedCity.charAt(0).toUpperCase() + selectedCity.slice(1)} için yaygın toprak tipleri öne çıkarıldı`, 'success');
}

// Varsayılan toprak tiplerini yükle
function loadDefaultSoilTypes() {
    const soilTypeSelect = document.getElementById('soil_type');
    if (!soilTypeSelect) return;
    
    // Varsayılan HTML yapısını geri yükle
    soilTypeSelect.innerHTML = `
        <optgroup label="🏜️ Ana Toprak Grupları">
            <option value="tınlı" selected>Tınlı Toprak (İdeal tarım)</option>
            <option value="killi">Killi Toprak (Ağır toprak)</option>
            <option value="kumlu">Kumlu Toprak (Hafif toprak)</option>
            <option value="siltli">Siltli Toprak (Orta ağır)</option>
        </optgroup>
        
        <optgroup label="🌾 Türkiye'nin Toprak Tipleri">
            <option value="alluviyal">Alüvyal Topraklar (Akarsu ağızları)</option>
            <option value="cernozem">Çernozem (Karadeniz bölgesi)</option>
            <option value="kestane">Kestane Rengi Topraklar (İç Anadolu)</option>
            <option value="akdeniz_kirmiisi">Akdeniz Kırmızısı (Güney sahil)</option>
            <option value="kahverengi_orman">Kahverengi Orman Toprakları</option>
            <option value="kolluval">Kolüvyal Topraklar (Yamaç etek)</option>
            <option value="hidromorf">Hidromorf Topraklar (Sulak alan)</option>
            <option value="regosol">Regosol (Genç toprak)</option>
            <option value="rendzina">Rendzina (Kireçli ana materyal)</option>
            <option value="solonetz">Solonetz (Tuzlu-alkali)</option>
            <option value="soloncak">Solonçak (Tuzlu toprak)</option>
            <option value="vertisol">Vertisol (Şişme-büzülme)</option>
        </optgroup>
        
        <optgroup label="🏔️ Özel Durumlar">
            <option value="organik">Organik Topraklar (Turba)</option>
            <option value="volkanik">Volkanik Topraklar (Andosol)</option>
            <option value="kirecsiz_kahverengi">Kireçsiz Kahverengi</option>
            <option value="kirec_topraklari">Kireç Toprakları</option>
            <option value="step">Step Toprakları</option>
            <option value="yuksek_dag">Yüksek Dağ Toprakları</option>
        </optgroup>
        
        <optgroup label="🌾 Karışım Topraklar">
            <option value="kumlu_tinli">Kumlu Tınlı Toprak</option>
            <option value="killi_tinli">Killi Tınlı Toprak</option>
            <option value="siltli_tinli">Siltli Tınlı Toprak</option>
            <option value="kumlu_killi">Kumlu Killi Toprak</option>
            <option value="siltli_killi">Siltli Killi Toprak</option>
            <option value="turba_tinli">Turba Tınlı Toprak</option>
        </optgroup>
    `;
}

// Event listener ekle
document.addEventListener('DOMContentLoaded', function() {
    const citySelect = document.getElementById('city_select');
    if (citySelect) {
        citySelect.addEventListener('change', updateSoilTypeOptions);
    }
});

// App'e ekle
if (typeof window.irrigationApp !== 'undefined') {
    window.irrigationApp.updateSoilTypeOptions = updateSoilTypeOptions;
}

// Geçmiş yönetimi için ek fonksiyonlar
IrrigationApp.prototype.setupHistoryEventListeners = function() {
    // Geçmişi göster butonu
    const showHistoryBtn = document.getElementById('show_history_btn');
    if (showHistoryBtn) {
        showHistoryBtn.addEventListener('click', () => this.loadHistory());
    }
    
    // İstatistikleri göster butonu
    const showStatsBtn = document.getElementById('show_stats_btn');
    if (showStatsBtn) {
        showStatsBtn.addEventListener('click', () => this.loadStats());
    }
    
    // Dışa aktar butonu
    const exportHistoryBtn = document.getElementById('export_history_btn');
    if (exportHistoryBtn) {
        exportHistoryBtn.addEventListener('click', () => this.exportHistory());
    }
    
    // Geçmişi temizle butonu
    const clearHistoryBtn = document.getElementById('clear_history_btn');
    if (clearHistoryBtn) {
        clearHistoryBtn.addEventListener('click', () => this.clearHistory());
    }
    
    // Geçmiş kapatma butonu
    const closeHistoryBtn = document.getElementById('close_history_btn');
    if (closeHistoryBtn) {
        closeHistoryBtn.addEventListener('click', () => this.closeHistory());
    }
};

IrrigationApp.prototype.toggleHistory = function() {
    const historySection = document.getElementById('history_section');
    if (historySection) {
        if (historySection.style.display === 'none') {
            historySection.style.display = 'block';
            this.loadHistory();
            // Geçmiş bölümüne yumuşak scroll
            setTimeout(() => {
                historySection.scrollIntoView({ 
                    behavior: 'smooth', 
                    block: 'nearest' 
                });
            }, 100);
        } else {
            historySection.style.display = 'none';
        }
    }
};

// Geçmiş kapatma fonksiyonu
IrrigationApp.prototype.closeHistory = function() {
    const historySection = document.getElementById('history_section');
    if (historySection) {
        historySection.style.display = 'none';
    }
};

IrrigationApp.prototype.loadHistory = async function() {
    try {
        const response = await fetch('/api/history?limit=20');
        const data = await response.json();
        
        if (data.success) {
            this.displayHistory(data.calculations);
            
            // History list'i göster, stats'ı gizle
            document.getElementById('history_list').style.display = 'block';
            document.getElementById('history_stats').style.display = 'none';
        } else {
            this.showError('Geçmiş kayıtları yüklenemedi');
        }
    } catch (error) {
        console.error('Geçmiş yükleme hatası:', error);
        this.showError('Geçmiş kayıtları yüklenirken hata oluştu');
    }
};

IrrigationApp.prototype.loadStats = async function() {
    try {
        const response = await fetch('/api/history/stats');
        const data = await response.json();
        
        if (data.success) {
            this.displayStats(data.statistics);
            
            // Stats'ı göster, history list'i gizle
            document.getElementById('history_stats').style.display = 'block';
            document.getElementById('history_list').style.display = 'none';
        } else {
            this.showError('İstatistikler yüklenemedi');
        }
    } catch (error) {
        console.error('İstatistik yükleme hatası:', error);
        this.showError('İstatistikler yüklenirken hata oluştu');
    }
};

IrrigationApp.prototype.displayHistory = function(calculations) {
    const container = document.getElementById('history_list');
    if (!container) return;
    
    if (calculations.length === 0) {
        container.innerHTML = `
            <div class="empty-history">
                <div class="empty-history-icon">📋</div>
                <h3>Henüz kayıt yok</h3>
                <p>İlk sulama hesaplamanızı yapın ve geçmiş burada görünecek.</p>
            </div>
        `;
        return;
    }
    
    const historyHTML = calculations.map(record => {
        const summary = record.summary || {};
        return `
            <div class="history-item" data-id="${record.id}">
                <div class="history-header">
                    <span class="history-id">${record.id}</span>
                    <span class="history-date">${record.date} ${record.time}</span>
                </div>
                
                <div class="history-summary">
                    <div class="summary-item">
                        <span class="summary-label">👤 Kullanıcı:</span>
                        <span class="summary-value">${summary.user_name || 'Anonim'}</span>
                    </div>
                    <div class="summary-item">
                        <span class="summary-label">🌱 Bitki:</span>
                        <span class="summary-value">${summary.crop_type || 'Bilinmiyor'}</span>
                    </div>
                    <div class="summary-item">
                        <span class="summary-label">📐 Alan:</span>
                        <span class="summary-value">${summary.field_area || '0 m²'}</span>
                    </div>
                    <div class="summary-item">
                        <span class="summary-label">💧 Su:</span>
                        <span class="summary-value">${summary.daily_water_need || '0 L/gün'}</span>
                    </div>
                    <div class="summary-item">
                        <span class="summary-label">💰 Maliyet:</span>
                        <span class="summary-value">${summary.monthly_cost || '0 TL/ay'}</span>
                    </div>
                    <div class="summary-item">
                        <span class="summary-label">🚿 Sulama:</span>
                        <span class="summary-value">${summary.irrigation_type || 'Bilinmiyor'}</span>
                    </div>
                </div>
                
                <div class="history-actions">
                    <button class="btn btn-small btn-info" onclick="app.viewHistoryDetails('${record.id}')">
                        👁️ Detaylar
                    </button>
                    <button class="btn btn-small btn-accent" onclick="app.deleteHistoryRecord('${record.id}')">
                        🗑️ Sil
                    </button>
                </div>
            </div>
        `;
    }).join('');
    
    container.innerHTML = historyHTML;
};

IrrigationApp.prototype.displayStats = function(stats) {
    const container = document.getElementById('history_stats');
    if (!container) return;
    
    const statsHTML = `
        <h3>📈 Geçmiş İstatistikleri</h3>
        <div class="stats-grid">
            <div class="stat-item">
                <div class="stat-value">${stats.total_calculations || 0}</div>
                <div class="stat-label">Toplam Hesaplama</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">${stats.unique_crops || 0}</div>
                <div class="stat-label">Farklı Bitki Türü</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">${stats.average_field_size || 0} m²</div>
                <div class="stat-label">Ortalama Tarla Alanı</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">${stats.total_water_calculated || 0} L</div>
                <div class="stat-label">Toplam Su Hesabı</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">${stats.most_used_crop || 'Yok'}</div>
                <div class="stat-label">En Çok Hesaplanan Bitki</div>
            </div>
            <div class="stat-item">
                <div class="stat-value">${stats.last_calculation ? new Date(stats.last_calculation).toLocaleDateString('tr-TR') : 'Hiç'}</div>
                <div class="stat-label">Son Hesaplama</div>
            </div>
        </div>
    `;
    
    container.innerHTML = statsHTML;
};

IrrigationApp.prototype.viewHistoryDetails = async function(recordId) {
    try {
        const response = await fetch(`/api/history/${recordId}`);
        const data = await response.json();
        
        if (data.success) {
            // Detayları modal veya yeni pencerede göster
            this.showHistoryModal(data.record);
        } else {
            this.showError('Kayıt detayları alınamadı');
        }
    } catch (error) {
        console.error('Kayıt detay hatası:', error);
        this.showError('Kayıt detayları yüklenirken hata oluştu');
    }
};

IrrigationApp.prototype.deleteHistoryRecord = async function(recordId) {
    if (!confirm('Bu kaydı silmek istediğinizden emin misiniz?')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/history/${recordId}`, {
            method: 'DELETE'
        });
        const data = await response.json();
        
        if (data.success) {
            this.showStatus('Kayıt silindi', 'success');
            this.loadHistory(); // Listeyi yenile
        } else {
            this.showError('Kayıt silinemedi');
        }
    } catch (error) {
        console.error('Kayıt silme hatası:', error);
        this.showError('Kayıt silinirken hata oluştu');
    }
};

IrrigationApp.prototype.exportHistory = async function() {
    try {
        const response = await fetch('/api/history/export?format=json');
        const data = await response.json();
        
        if (data.success) {
            this.showStatus('Geçmiş başarıyla dışa aktarıldı: ' + data.file_path, 'success');
        } else {
            this.showError('Dışa aktarma başarısız');
        }
    } catch (error) {
        console.error('Dışa aktarma hatası:', error);
        this.showError('Dışa aktarma sırasında hata oluştu');
    }
};

IrrigationApp.prototype.clearHistory = async function() {
    if (!confirm('Tüm geçmiş kayıtlarını silmek istediğinizden emin misiniz? Bu işlem geri alınamaz.')) {
        return;
    }
    
    // Bu özellik backend'de implement edilmeli
    this.showStatus('Geçmiş temizleme özelliği henüz aktif değil', 'info');
};

IrrigationApp.prototype.showHistoryModal = function(record) {
    // Basit bir alert ile detayları göster (daha sonra modal yapılabilir)
    const details = JSON.stringify(record, null, 2);
    alert('Kayıt Detayları:\n\n' + details);
};
