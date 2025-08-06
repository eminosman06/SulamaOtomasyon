import math
from datetime import datetime, timedelta

class CalculationUtils:
    """
    Sulama hesaplamaları için yardımcı fonksiyonlar
    """
    
    @staticmethod
    def convert_units(value, from_unit, to_unit):
        """
        Birim dönüştürme fonksiyonu
        
        Args:
            value (float): Dönüştürülecek değer
            from_unit (str): Kaynak birim
            to_unit (str): Hedef birim
            
        Returns:
            float: Dönüştürülmüş değer
        """
        conversions = {
            # Hacim dönüşümleri
            ('l', 'm3'): 0.001,
            ('m3', 'l'): 1000,
            ('gallon', 'l'): 3.78541,
            ('l', 'gallon'): 0.264172,
            
            # Alan dönüşümleri
            ('m2', 'hectare'): 0.0001,
            ('hectare', 'm2'): 10000,
            ('m2', 'acre'): 0.000247105,
            ('acre', 'm2'): 4046.86,
            
            # Hız dönüşümleri
            ('m/s', 'km/h'): 3.6,
            ('km/h', 'm/s'): 0.277778,
            ('l/s', 'l/min'): 60,
            ('l/min', 'l/s'): 0.0166667,
            
            # Sıcaklık - özel durum
            ('c', 'f'): lambda x: x * 9/5 + 32,
            ('f', 'c'): lambda x: (x - 32) * 5/9,
            ('c', 'k'): lambda x: x + 273.15,
            ('k', 'c'): lambda x: x - 273.15
        }
        
        key = (from_unit.lower(), to_unit.lower())
        
        if key in conversions:
            conversion = conversions[key]
            if callable(conversion):
                return conversion(value)
            else:
                return value * conversion
        else:
            # Aynı birimse dönüştürme yapma
            if from_unit.lower() == to_unit.lower():
                return value
            else:
                raise ValueError(f"Birim dönüştürme desteklenmiyor: {from_unit} -> {to_unit}")
    
    @staticmethod
    def calculate_field_efficiency(irrigation_type, soil_type='medium'):
        """
        Tarla verimliliği hesaplama
        
        Args:
            irrigation_type (str): Sulama türü
            soil_type (str): Toprak türü
            
        Returns:
            float: Verimlilik katsayısı (0-1)
        """
        base_efficiency = {
            'drip': 0.9,
            'micro_spray': 0.85,
            'sprinkler': 0.75,
            'furrow': 0.6,
            'flood': 0.45,
            'center_pivot': 0.8
        }
        
        soil_modifiers = {
            'sandy': 0.9,   # Kum - hızlı drenaj
            'loam': 1.0,    # Balçık - ideal
            'clay': 1.1,    # Kil - yavaş drenaj
            'medium': 1.0   # Orta
        }
        
        base = base_efficiency.get(irrigation_type.lower(), 0.7)
        modifier = soil_modifiers.get(soil_type.lower(), 1.0)
        
        return min(0.95, base * modifier)
    
    @staticmethod
    def calculate_water_cost(volume_m3, unit_cost_per_m3=2.5):
        """
        Su maliyeti hesaplama
        
        Args:
            volume_m3 (float): Su hacmi (m³)
            unit_cost_per_m3 (float): m³ başına maliyet (TL)
            
        Returns:
            dict: Maliyet bilgileri
        """
        daily_cost = volume_m3 * unit_cost_per_m3
        weekly_cost = daily_cost * 7
        monthly_cost = daily_cost * 30
        yearly_cost = daily_cost * 365
        
        return {
            'daily_cost_tl': round(daily_cost, 2),
            'weekly_cost_tl': round(weekly_cost, 2),
            'monthly_cost_tl': round(monthly_cost, 2),
            'yearly_cost_tl': round(yearly_cost, 2),
            'unit_cost': unit_cost_per_m3
        }
    
    @staticmethod
    def validate_sensor_data(sensor_data):
        """
        Sensör verilerini doğrula
        
        Args:
            sensor_data (dict): Sensör verileri
            
        Returns:
            dict: Doğrulama sonucu
        """
        warnings = []
        errors = []
        
        # Sıcaklık kontrolü
        temp = sensor_data.get('temperature', 0)
        if temp < -40 or temp > 60:
            errors.append(f"Sıcaklık değeri aralık dışı: {temp}°C")
        elif temp < 0 or temp > 45:
            warnings.append(f"Sıcaklık değeri normal dışı: {temp}°C")
        
        # Nem kontrolü
        humidity = sensor_data.get('humidity', 0)
        if humidity < 0 or humidity > 100:
            errors.append(f"Nem değeri aralık dışı: {humidity}%")
        
        # Toprak nemi kontrolü
        soil_moisture = sensor_data.get('soil_moisture', 0)
        if soil_moisture < 0 or soil_moisture > 100:
            errors.append(f"Toprak nemi aralık dışı: {soil_moisture}%")
        
        # Rüzgar hızı kontrolü
        wind_speed = sensor_data.get('wind_speed', 0)
        if wind_speed < 0 or wind_speed > 200:
            errors.append(f"Rüzgar hızı aralık dışı: {wind_speed} km/h")
        
        return {
            'is_valid': len(errors) == 0,
            'warnings': warnings,
            'errors': errors
        }
    
    @staticmethod
    def interpolate_weather_data(current_data, forecast_data, target_hour=12):
        """
        Hava durumu verilerini interpolasyon ile düzelt
        
        Args:
            current_data (dict): Mevcut veriler
            forecast_data (list): Tahmin verileri
            target_hour (int): Hedef saat
            
        Returns:
            dict: İnterpolasyon edilmiş veriler
        """
        # Basit doğrusal interpolasyon
        if not forecast_data:
            return current_data
        
        # Mevcut saat
        current_hour = datetime.now().hour
        
        # Hedef saate göre ağırlık hesapla
        if current_hour <= target_hour:
            weight = (target_hour - current_hour) / 24
        else:
            weight = (24 - current_hour + target_hour) / 24
        
        # İlk tahmin verisini al
        next_forecast = forecast_data[0] if forecast_data else current_data
        
        # İnterpolasyon
        interpolated = {}
        for key in ['temperature', 'humidity', 'wind_speed', 'solar_radiation']:
            current_val = current_data.get(key, 0)
            forecast_val = next_forecast.get(key, current_val)
            interpolated[key] = current_val + (forecast_val - current_val) * weight
        
        return interpolated
    
    @staticmethod
    def format_duration(hours):
        """
        Süreyi okunabilir formatta göster
        
        Args:
            hours (float): Saat cinsinden süre
            
        Returns:
            str: Formatlanmış süre
        """
        if hours < 1:
            minutes = int(hours * 60)
            return f"{minutes} dakika"
        elif hours < 24:
            h = int(hours)
            m = int((hours - h) * 60)
            if m > 0:
                return f"{h} saat {m} dakika"
            else:
                return f"{h} saat"
        else:
            days = int(hours / 24)
            remaining_hours = int(hours % 24)
            if remaining_hours > 0:
                return f"{days} gün {remaining_hours} saat"
            else:
                return f"{days} gün"
    
    @staticmethod
    def calculate_seasonal_adjustment(date, latitude=39.9334):
        """
        Mevsimsel düzeltme katsayısı hesapla
        
        Args:
            date (datetime): Tarih
            latitude (float): Enlem
            
        Returns:
            float: Mevsimsel katsayı
        """
        day_of_year = date.timetuple().tm_yday
        
        # Güneş açısı hesaplama
        solar_declination = 23.45 * math.sin(math.radians(360 * (284 + day_of_year) / 365))
        
        # Gün uzunluğu hesaplama
        hour_angle = math.acos(-math.tan(math.radians(latitude)) * 
                              math.tan(math.radians(solar_declination)))
        daylight_hours = 2 * hour_angle * 12 / math.pi
        
        # 0.8 ile 1.2 arasında normalleştir
        seasonal_factor = 0.8 + 0.4 * (daylight_hours - 8) / 8
        
        return max(0.8, min(1.2, seasonal_factor))
    
    @staticmethod
    def generate_irrigation_calendar(start_date, crop_type, field_area, days=30):
        """
        Sulama takvimi oluştur
        
        Args:
            start_date (datetime): Başlangıç tarihi
            crop_type (str): Bitki türü
            field_area (float): Tarla alanı
            days (int): Kaç günlük takvim
            
        Returns:
            list: Sulama takvimi
        """
        calendar = []
        
        for i in range(days):
            date = start_date + timedelta(days=i)
            
            # Mevsimsel düzeltme
            seasonal_factor = CalculationUtils.calculate_seasonal_adjustment(date)
            
            # Hafta içi/hafta sonu düzeltmesi (isteğe bağlı)
            weekday_factor = 1.0
            if date.weekday() >= 5:  # Hafta sonu
                weekday_factor = 0.9
            
            calendar.append({
                'date': date.strftime('%Y-%m-%d'),
                'day_name': date.strftime('%A'),
                'seasonal_factor': round(seasonal_factor, 3),
                'weekday_factor': weekday_factor,
                'recommended_irrigation': seasonal_factor > 0.95
            })
        
        return calendar
