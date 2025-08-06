import requests
import json
import math
from datetime import datetime
from config import Config

class WeatherAPI:
    """
    Hava durumu verileri için API sınıfı
    wttr.in (tamamen ücretsiz) ve OpenWeatherMap API desteği
    """
    
    def __init__(self, api_key=None):
        self.api_key = api_key or Config.OPENWEATHER_API_KEY
        self.openweather_base_url = "http://api.openweathermap.org/data/2.5"
        
    def get_current_weather(self, lat, lng):
        """
        Mevcut hava durumu verilerini al - Önce wttr.in (tamamen ücretsiz) dene
        
        Args:
            lat (float): Enlem
            lng (float): Boylam
            
        Returns:
            dict: Hava durumu verileri
        """
        try:
            # Önce wttr.in'i dene (tamamen ücretsiz, API anahtarı gerektirmez)
            print(f"🌤️ wttr.in API çağrısı: {lat}, {lng}")
            return self._get_wttr_weather(lat, lng)
            
        except Exception as e:
            print(f"❌ wttr.in hatası: {e}")
            
            # wttr.in başarısız olursa OpenWeatherMap'i dene
            try:
                return self._get_openweather_current(lat, lng)
            except Exception as e2:
                print(f"❌ OpenWeatherMap API hatası: {e2}")
                return self._get_sensor_based_weather(lat, lng)
    
    def _get_wttr_weather(self, lat, lng):
        """
        wttr.in'den güncel hava durumu al (tamamen ücretsiz, API anahtarı gerektirmez)
        """
        # wttr.in JSON formatında veri al
        url = f"https://wttr.in/{lat},{lng}?format=j1"
        
        # Headers ekleyerek bot olduğumuzu belirtmeyiz
        headers = {
            'User-Agent': 'curl/7.68.0'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            current = data.get('current_condition', [{}])[0]
            
            # Sıcaklık Celsius'a çevir
            temp_c = int(current.get('temp_C', 25))
            humidity = int(current.get('humidity', 60))
            wind_kph = int(current.get('windspeedKmph', 5))
            
            # Solar radyasyon tahmini (saat ve hava durumuna göre)
            weather_desc = current.get('weatherDesc', [{}])[0].get('value', 'Clear')
            solar_radiation = self._estimate_solar_from_weather(weather_desc, lat)
            
            weather_data = {
                'temperature': temp_c,
                'humidity': humidity,
                'wind_speed': wind_kph,
                'solar_radiation': solar_radiation,
                'pressure': int(current.get('pressure', 1013)),
                'cloud_cover': int(current.get('cloudcover', 0)),
                'description': weather_desc,
                'source': 'wttr.in',
                'location': f"({lat:.2f}°N, {lng:.2f}°E)"
            }
            
            print(f"✅ wttr.in'den alınan sıcaklık: {weather_data['temperature']}°C")
            print(f"✅ Nem: {weather_data['humidity']}%, Rüzgar: {weather_data['wind_speed']} km/h")
            print(f"✅ Durum: {weather_desc}, Solar: {solar_radiation} MJ/m²/gün")
            
            return weather_data
        else:
            raise Exception(f"wttr.in API yanıt hatası: {response.status_code}")
    
    def _estimate_solar_from_weather(self, weather_desc, lat):
        """
        Hava durumu açıklamasından güneş radyasyonu tahmini
        """
        weather_desc_lower = weather_desc.lower()
        hour = datetime.now().hour
        
        # Gece saatleri
        if hour < 6 or hour > 20:
            return 0
        
        # Hava durumuna göre base radyasyon
        if any(word in weather_desc_lower for word in ['clear', 'sunny', 'açık']):
            base_radiation = 25
        elif any(word in weather_desc_lower for word in ['partly', 'kısmen', 'parçalı']):
            base_radiation = 18
        elif any(word in weather_desc_lower for word in ['cloudy', 'bulutlu', 'overcast']):
            base_radiation = 12
        elif any(word in weather_desc_lower for word in ['rain', 'yağmur', 'drizzle']):
            base_radiation = 8
        else:
            base_radiation = 15  # Default
        
        # Saat faktörü
        hour_factor = math.sin(math.pi * (hour - 6) / 14)
        hour_factor = max(0, hour_factor)
        
        # Mevsim faktörü
        month = datetime.now().month
        season_factor = 0.8 + 0.4 * math.sin(math.pi * (month - 3) / 6)
        
        # Enlem faktörü
        lat_factor = 1.0 - abs(lat - 40) / 50
        lat_factor = max(0.7, min(1.3, lat_factor))
        
        solar_radiation = base_radiation * hour_factor * season_factor * lat_factor
        
        return round(max(0, solar_radiation), 1)
    
    def _get_openweather_current(self, lat, lng):
        """
        OpenWeatherMap API'den güncel hava durumu al
        """
        if not self.api_key or self.api_key == 'demo-key':
            raise Exception("OpenWeatherMap API anahtarı bulunamadı")
            
        url = f"{self.openweather_base_url}/weather"
        params = {
            'lat': lat,
            'lon': lng,
            'appid': self.api_key,
            'units': 'metric',
            'lang': 'tr'
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return self._parse_openweather_current(data)
        else:
            raise Exception(f"OpenWeatherMap API yanıt hatası: {response.status_code}")
    
    def _parse_openweather_current(self, data):
        """
        OpenWeather API yanıtını işle
        """
        main = data.get('main', {})
        wind = data.get('wind', {})
        weather = data.get('weather', [{}])[0]
        
        # Güneş radyasyonu tahmini
        cloud_cover = data.get('clouds', {}).get('all', 0)
        solar_radiation = self._estimate_solar_radiation_simple(cloud_cover)
        
        return {
            'temperature': main.get('temp', 20),
            'humidity': main.get('humidity', 60),
            'wind_speed': wind.get('speed', 2) * 3.6,  # m/s to km/h
            'solar_radiation': solar_radiation,
            'description': weather.get('description', 'Açık'),
            'source': 'openweathermap',
            'location': f"Lat: {data.get('coord', {}).get('lat', 0)}, Lon: {data.get('coord', {}).get('lon', 0)}"
        }
    
    def _estimate_solar_radiation(self, lat, lng):
        """
        Güneş radyasyonu tahmini (konum ve saat bazında)
        """
        # Basit güneş radyasyonu tahmini
        hour = datetime.now().hour
        
        # Gece saatleri
        if hour < 6 or hour > 20:
            return 0
        
        # Gündüz saatleri için temel radyasyon
        base_radiation = 25  # MJ/m²/gün max değer
        
        # Saat faktörü (öğle saatlerinde max)
        hour_factor = math.sin(math.pi * (hour - 6) / 14)
        hour_factor = max(0, hour_factor)
        
        # Mevsim faktörü (yaklaşık)
        month = datetime.now().month
        season_factor = 0.8 + 0.4 * math.sin(math.pi * (month - 3) / 6)
        
        # Enlem faktörü
        lat_factor = 1.0 - abs(lat) / 90 * 0.3
        
        solar_radiation = base_radiation * hour_factor * season_factor * lat_factor
        
        return round(solar_radiation, 1)
    
    def _estimate_solar_radiation_simple(self, cloud_cover):
        """
        Basit güneş radyasyonu tahmini (bulut örtüsü bazında)
        """
        base_radiation = 20  # MJ/m²/gün
        cloud_factor = (100 - cloud_cover) / 100
        return round(base_radiation * cloud_factor, 1)
    
    def get_forecast(self, lat, lng, days=5):
        """
        Hava durumu tahmini al
        
        Args:
            lat (float): Enlem
            lng (float): Boylam
            days (int): Kaç günlük tahmin
            
        Returns:
            list: Günlük hava durumu tahminleri
        """
        try:
            url = f"{self.base_url}/forecast"
            params = {
                'lat': lat,
                'lon': lng,
                'appid': self.api_key,
                'units': 'metric',
                'lang': 'tr'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_forecast(data, days)
            else:
                return self._get_default_forecast(days)
                
        except Exception as e:
            print(f"Hava durumu tahmini alınamadı: {e}")
            return self._get_default_forecast(days)
    
    def _parse_current_weather(self, data):
        """
        OpenWeather API yanıtını işle
        """
        main = data.get('main', {})
        wind = data.get('wind', {})
        weather = data.get('weather', [{}])[0]
        
        # Güneş radyasyonu tahmini (basit hesaplama)
        cloud_cover = data.get('clouds', {}).get('all', 0)
        solar_radiation = self._estimate_solar_radiation(
            cloud_cover, 
            datetime.now().hour
        )
        
        return {
            'temperature': main.get('temp', 20),
            'humidity': main.get('humidity', 60),
            'pressure': main.get('pressure', 1013),
            'wind_speed': wind.get('speed', 2) * 3.6,  # m/s to km/h
            'wind_direction': wind.get('deg', 0),
            'cloud_cover': cloud_cover,
            'solar_radiation': solar_radiation,
            'description': weather.get('description', 'Açık'),
            'timestamp': datetime.now().isoformat()
        }
    
    def _parse_forecast(self, data, days):
        """
        5 günlük tahmin verilerini işle
        """
        forecast_list = data.get('list', [])
        daily_forecasts = []
        
        # Her gün için ortalama değerleri hesapla
        current_date = None
        daily_data = []
        
        for item in forecast_list[:days*8]:  # 3 saatlik veriler, 8 = 24/3
            dt = datetime.fromtimestamp(item['dt'])
            date_str = dt.strftime('%Y-%m-%d')
            
            if current_date != date_str:
                if daily_data:
                    daily_forecasts.append(self._calculate_daily_average(daily_data))
                daily_data = []
                current_date = date_str
            
            daily_data.append({
                'temp': item['main']['temp'],
                'humidity': item['main']['humidity'],
                'wind_speed': item['wind']['speed'] * 3.6,
                'cloud_cover': item['clouds']['all'],
                'hour': dt.hour
            })
        
        if daily_data:
            daily_forecasts.append(self._calculate_daily_average(daily_data))
        
        return daily_forecasts[:days]
    
    def _calculate_daily_average(self, hourly_data):
        """
        Saatlik verilerden günlük ortalama hesapla
        """
        if not hourly_data:
            return self._get_default_weather()
        
        avg_temp = sum(item['temp'] for item in hourly_data) / len(hourly_data)
        avg_humidity = sum(item['humidity'] for item in hourly_data) / len(hourly_data)
        avg_wind = sum(item['wind_speed'] for item in hourly_data) / len(hourly_data)
        avg_clouds = sum(item['cloud_cover'] for item in hourly_data) / len(hourly_data)
        
        # Günlük güneş radyasyonu tahmini
        solar_radiation = self._estimate_daily_solar_radiation(avg_clouds)
        
        return {
            'temperature': round(avg_temp, 1),
            'humidity': round(avg_humidity, 1),
            'wind_speed': round(avg_wind, 1),
            'cloud_cover': round(avg_clouds, 1),
            'solar_radiation': round(solar_radiation, 2)
        }
    
    def _estimate_solar_radiation(self, cloud_cover, hour):
        """
        Güneş radyasyonu tahmini
        
        Args:
            cloud_cover (float): Bulut örtüsü yüzdesi
            hour (int): Saat
            
        Returns:
            float: Tahmini güneş radyasyonu (MJ/m²/gün)
        """
        # Günlük maksimum radyasyon (açık havada)
        max_radiation = 25  # MJ/m²/gün
        
        # Saatlik düzeltme (basit sinüs dalgası)
        if 6 <= hour <= 18:
            hour_factor = abs(math.sin((hour - 6) * math.pi / 12))
        else:
            hour_factor = 0
        
        # Bulut düzeltmesi
        cloud_factor = 1 - (cloud_cover / 100) * 0.8
        
        return max_radiation * hour_factor * cloud_factor
    
    def _estimate_daily_solar_radiation(self, cloud_cover):
        """
        Günlük güneş radyasyonu tahmini
        """
        import math
        
        # Türkiye için ortalama değer
        max_daily_radiation = 20  # MJ/m²/gün
        
        # Bulut düzeltmesi
        cloud_factor = 1 - (cloud_cover / 100) * 0.75
        
        return max_daily_radiation * cloud_factor
    
    def _get_sensor_based_weather(self, lat, lng):
        """
        API olmadığında konum ve mevsime göre makul hava durumu tahmini
        
        Args:
            lat (float): Enlem
            lng (float): Boylam
            
        Returns:
            dict: Tahmini hava durumu
        """
        import calendar
        from datetime import datetime
        
        now = datetime.now()
        month = now.month
        hour = now.hour
        
        # Türkiye için enlem bazlı sıcaklık ayarlaması
        # Güney (36°N) - Kuzey (42°N) arası
        if lat > 41:        # Kuzey (Karadeniz)
            base_temp_adjustment = -3
        elif lat > 38:      # Orta (İç Anadolu)
            base_temp_adjustment = 0
        else:               # Güney (Akdeniz)
            base_temp_adjustment = +3
        
        # Mevsimsel sıcaklık hesaplama
        seasonal_temps = {
            12: 5, 1: 3, 2: 6,      # Kış
            3: 12, 4: 18, 5: 23,    # İlkbahar
            6: 28, 7: 32, 8: 31,    # Yaz
            9: 26, 10: 19, 11: 12   # Sonbahar
        }
        
        base_temp = seasonal_temps.get(month, 20)
        
        # Günlük sıcaklık dalgalanması
        if 6 <= hour <= 18:  # Gündüz
            hour_adjustment = min(8, (hour - 6) * 0.8)
        else:  # Gece
            hour_adjustment = -5
        
        estimated_temp = base_temp + base_temp_adjustment + hour_adjustment
        
        # Mevsimsel nem hesaplama
        if month in [12, 1, 2]:    # Kış
            estimated_humidity = 75
        elif month in [6, 7, 8]:   # Yaz
            estimated_humidity = 45
        else:                      # İlkbahar/Sonbahar
            estimated_humidity = 60
        
        # Bölgesel nem düzeltmesi
        if lat > 41:  # Karadeniz (nemli)
            estimated_humidity += 15
        elif lat < 37:  # Akdeniz (kuru)
            estimated_humidity -= 10
        
        # Mevsimsel rüzgar
        seasonal_wind = {
            12: 8, 1: 9, 2: 7,      # Kış (rüzgarlı)
            3: 6, 4: 5, 5: 4,       # İlkbahar
            6: 3, 7: 2, 8: 3,       # Yaz (sakin)
            9: 5, 10: 6, 11: 7      # Sonbahar
        }
        
        estimated_wind = seasonal_wind.get(month, 5)
        
        # Güneş radyasyonu (mevsimsel)
        solar_radiation_by_month = {
            12: 8, 1: 10, 2: 13,    # Kış
            3: 16, 4: 20, 5: 23,    # İlkbahar
            6: 25, 7: 27, 8: 24,    # Yaz
            9: 19, 10: 15, 11: 11   # Sonbahar
        }
        
        estimated_solar = solar_radiation_by_month.get(month, 15)
        
        return {
            'temperature': round(max(-10, min(45, estimated_temp)), 1),
            'humidity': round(max(20, min(90, estimated_humidity)), 1),
            'pressure': 1013,
            'wind_speed': estimated_wind,
            'wind_direction': 0,
            'cloud_cover': 30,
            'solar_radiation': estimated_solar,
            'description': f'Tahmini hava durumu (Konum: {lat:.2f}°N)',
            'timestamp': datetime.now().isoformat(),
            'source': 'estimated'
        }
    
    def _get_default_weather(self):
        """
        API erişimi olmadığında varsayılan hava durumu
        """
        return {
            'temperature': 20,
            'humidity': 60,
            'pressure': 1013,
            'wind_speed': 5,
            'wind_direction': 0,
            'cloud_cover': 30,
            'solar_radiation': 15,
            'description': 'Orta bulutlu (Tahmini)',
            'timestamp': datetime.now().isoformat()
        }
    
    def _get_default_forecast(self, days):
        """
        Varsayılan hava durumu tahmini
        """
        forecasts = []
        for i in range(days):
            forecasts.append({
                'temperature': 20 + i,
                'humidity': 60,
                'wind_speed': 5,
                'cloud_cover': 30,
                'solar_radiation': 15
            })
        return forecasts
    
    def get_weather_data(self, lat, lng, location=None):
        """
        Hava durumu verilerini al (app.py uyumluluğu için)
        
        Args:
            lat (float): Enlem
            lng (float): Boylam 
            location (str): Konum adı (opsiyonel)
            
        Returns:
            dict: Hava durumu verileri
        """
        return self.get_current_weather(lat, lng)
