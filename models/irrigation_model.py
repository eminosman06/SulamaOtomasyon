import numpy as np
from datetime import datetime, timedelta
import math
from data_sources.turkey_data import TurkeyData

class IrrigationModel:
    """
    TAGEM suET benzeri sulama hesaplama modeli
    Penman-Monteith metodolojisi temel alınarak geliştirilmiştir
    """
    
    def __init__(self):
        self.model_name = "DSI Sulama AI v1.0"
        
    def calculate_et0_penman_monteith(self, temperature, humidity, wind_speed, 
                                     solar_radiation, altitude=500):
        """
        Referans Evapotranspiration (ET0) hesaplama
        Penman-Monteith denklemi kullanılarak
        
        Args:
            temperature (float): Günlük ortalama sıcaklık (°C)
            humidity (float): Bağıl nem (%)
            wind_speed (float): Rüzgar hızı (km/h)
            solar_radiation (float): Güneş radyasyonu (MJ/m²/gün)
            altitude (float): Rakım (m)
            
        Returns:
            float: ET0 değeri (mm/gün)
        """
        try:
            # Sabitler
            gamma = 0.665 * (101.3 * ((293 - 0.0065 * altitude) / 293) ** 5.26)
            
            # Doymuş buhar basıncı eğrisi
            delta = 4098 * (0.6108 * math.exp(17.27 * temperature / (temperature + 237.3))) / \
                    ((temperature + 237.3) ** 2)
            
            # Doymuş buhar basıncı
            es = 0.6108 * math.exp(17.27 * temperature / (temperature + 237.3))
            
            # Gerçek buhar basıncı
            ea = es * humidity / 100
            
            # Rüzgar hızını m/s'ye çevir
            wind_ms = wind_speed * 1000 / 3600
            
            # Net radyasyon (basitleştirilmiş)
            rn = solar_radiation * 0.77  # Net radyasyon yaklaşık %77'si
            
            # Toprak ısı akısı (günlük hesapta ihmal edilebilir)
            g = 0
            
            # Penman-Monteith denklemi
            numerator = 0.408 * delta * (rn - g) + gamma * 900 / (temperature + 273) * \
                       wind_ms * (es - ea)
            denominator = delta + gamma * (1 + 0.34 * wind_ms)
            
            et0 = numerator / denominator
            
            return max(0, et0)
            
        except Exception as e:
            print(f"ET0 hesaplama hatası: {e}")
            # Basit hesaplama ile fallback
            return self.calculate_et0_simple(temperature, humidity, wind_speed)
    
    def calculate_et0_simple(self, temperature, humidity, wind_speed):
        """
        Basitleştirilmiş ET0 hesaplama (Blaney-Criddle benzeri)
        """
        # Basit formül: ET0 = k * T * (1 + RH/100) * (1 + WS/10)
        k = 0.0023
        et0 = k * (temperature + 17.8) * math.sqrt(abs(temperature - humidity/2)) * \
              (1 + wind_speed/50)
        return max(0, et0)
    
    def calculate_crop_water_requirement(self, et0, kc_coefficient, field_area, 
                                       irrigation_efficiency=0.8, soil_type=None):
        """
        Bitki su ihtiyacı hesaplama - Toprak tipine göre geliştirilmiş
        
        Args:
            et0 (float): Referans evapotranspiration (mm/gün)
            kc_coefficient (float): Bitki katsayısı
            field_area (float): Tarla alanı (m²)
            irrigation_efficiency (float): Sulama verimi (0-1)
            soil_type (str): Toprak tipi
            
        Returns:
            dict: Su ihtiyacı verileri
        """
        # Günlük bitki su ihtiyacı (mm/gün)
        etc = et0 * kc_coefficient
        
        # Toprak tipine göre verim düzeltmesi
        final_efficiency = irrigation_efficiency
        soil_data = None
        if soil_type:
            soil_data = TurkeyData.get_soil_data(soil_type)
            if soil_data:
                soil_efficiency = soil_data['irrigation_efficiency']
                final_efficiency = irrigation_efficiency * soil_efficiency
                print(f"🌱 Toprak verimi düzeltmesi: {irrigation_efficiency:.2f} × {soil_efficiency:.2f} = {final_efficiency:.2f}")
        
        # Toplam su ihtiyacı (L/gün)
        daily_water_need_liters = etc * field_area
        
        # Sulama verimi göz önünde bulundurarak gerçek su ihtiyacı
        actual_water_need = daily_water_need_liters / final_efficiency
        
        # m³ cinsinden
        water_need_m3 = actual_water_need / 1000
        
        return {
            'etc_mm_day': round(etc, 2),
            'daily_water_need_liters': round(daily_water_need_liters, 1),
            'actual_water_need_liters': round(actual_water_need, 1),
            'water_need_m3': round(water_need_m3, 3),
            'weekly_water_need_m3': round(water_need_m3 * 7, 2),
            'irrigation_efficiency': round(final_efficiency, 3),
            'soil_efficiency': round(soil_data['irrigation_efficiency'], 3) if soil_data else None
        }
    
    def calculate_irrigation_schedule(self, water_need_m3, flow_rate_ls, 
                                    max_daily_hours=8):
        """
        Sulama programı hesaplama
        
        Args:
            water_need_m3 (float): Günlük su ihtiyacı (m³)
            flow_rate_ls (float): Akış hızı (L/s)
            max_daily_hours (int): Günlük maksimum sulama süresi
            
        Returns:
            dict: Sulama programı
        """
        # Günlük sulama süresi (saat)
        water_need_liters = water_need_m3 * 1000
        daily_hours_needed = water_need_liters / (flow_rate_ls * 3600)
        
        if daily_hours_needed <= max_daily_hours:
            # Günde bir kez sulama yeterli
            schedule = {
                'frequency': 'daily',
                'duration_hours': round(daily_hours_needed, 2),
                'duration_minutes': round(daily_hours_needed * 60, 1),
                'sessions_per_day': 1,
                'water_per_session_m3': round(water_need_m3, 3)
            }
        else:
            # Günde birden fazla seans gerekli
            sessions_needed = math.ceil(daily_hours_needed / max_daily_hours)
            duration_per_session = daily_hours_needed / sessions_needed
            water_per_session = water_need_m3 / sessions_needed
            
            schedule = {
                'frequency': 'multiple_daily',
                'duration_hours': round(duration_per_session, 2),
                'duration_minutes': round(duration_per_session * 60, 1),
                'sessions_per_day': sessions_needed,
                'water_per_session_m3': round(water_per_session, 3)
            }
        
        return schedule
    
    def soil_moisture_adjustment(self, base_water_need, current_moisture, 
                               field_capacity=70, wilting_point=25, soil_type="loam"):
        """
        Geliştirilmiş toprak nemi düzeltmesi - Modern tarımsal standartlar
        
        Args:
            base_water_need (float): Temel su ihtiyacı
            current_moisture (float): Mevcut toprak nemi (%)
            field_capacity (float): Tarla kapasitesi (%)
            wilting_point (float): Solma noktası (%)
            soil_type (str): Toprak tipi (clay, loam, sand)
            
        Returns:
            float: Düzeltilmiş su ihtiyacı
        """
        # Toprak tipine göre düzeltmeler (MAD - Management Allowed Depletion)
        soil_adjustments = {
            'clay': {'fc': 45, 'wp': 25, 'mad': 0.5},      # Killi toprak
            'loam': {'fc': 35, 'wp': 15, 'mad': 0.55},     # Balçık toprak  
            'sand': {'fc': 15, 'wp': 5, 'mad': 0.75},      # Kumlu toprak
            'silt': {'fc': 40, 'wp': 20, 'mad': 0.6}       # Siltli toprak
        }
        
        soil_data = soil_adjustments.get(soil_type, soil_adjustments['loam'])
        
        # Kullanılabilir su (Available Water)
        available_water = field_capacity - wilting_point
        
        # Kritik nem seviyesi (Management Allowed Depletion - MAD)
        critical_moisture = field_capacity - (available_water * soil_data['mad'])
        
        if current_moisture <= wilting_point:
            # Solma noktası - Acil sulama (150% su ver - daha konservatif)
            return base_water_need * 1.5
        elif current_moisture <= critical_moisture:
            # Kritik seviye - Normal sulama (120% su ver)
            adjustment_factor = 1.0 + ((critical_moisture - current_moisture) / critical_moisture) * 0.2
            return base_water_need * adjustment_factor
        elif current_moisture >= field_capacity:
            # Toprak doygun - Su verme (50% azalt)
            return base_water_need * 0.5
        else:
            # Normal durum - Hafif düzeltme
            moisture_ratio = (field_capacity - current_moisture) / (field_capacity - critical_moisture)
            adjustment_factor = 1.0 + (moisture_ratio * 0.1)  # Max %10 artış
            return base_water_need * adjustment_factor
    
    def calculate_climate_adjustment(self, temperature, humidity, wind_speed, region="mediterranean"):
        """
        İklim bölgesine göre düzeltme faktörleri
        
        Args:
            temperature (float): Sıcaklık (°C)
            humidity (float): Nem (%)
            wind_speed (float): Rüzgar hızı (km/h)
            region (str): İklim bölgesi
            
        Returns:
            float: İklim düzeltme faktörü
        """
        climate_factors = {
            'mediterranean': {'temp_factor': 1.0, 'humidity_factor': 1.0},
            'continental': {'temp_factor': 1.1, 'humidity_factor': 0.9},
            'coastal': {'temp_factor': 0.9, 'humidity_factor': 1.1},
            'arid': {'temp_factor': 1.2, 'humidity_factor': 0.8}
        }
        
        base_factor = climate_factors.get(region, climate_factors['mediterranean'])
        
        # Sıcaklık stress faktörü
        if temperature > 35:
            temp_stress = 1.2  # Aşırı sıcak
        elif temperature > 30:
            temp_stress = 1.1  # Sıcak
        elif temperature < 15:
            temp_stress = 0.8  # Soğuk
        else:
            temp_stress = 1.0  # Normal
        
        # Nem stress faktörü
        if humidity < 30:
            humidity_stress = 1.15  # Çok kuru hava
        elif humidity < 50:
            humidity_stress = 1.05  # Kuru hava
        elif humidity > 80:
            humidity_stress = 0.95  # Nemli hava
        else:
            humidity_stress = 1.0   # Normal nem
        
        # Rüzgar stress faktörü  
        if wind_speed > 15:
            wind_stress = 1.15  # Rüzgarlı
        elif wind_speed < 2:
            wind_stress = 0.95  # Rüzgarsız
        else:
            wind_stress = 1.0   # Normal
        
        # Entegre iklim faktörü
        climate_adjustment = (temp_stress * base_factor['temp_factor'] + 
                            humidity_stress * base_factor['humidity_factor'] + 
                            wind_stress) / 3
        
        return round(climate_adjustment, 3)
    
    def get_updated_kc_coefficients(self):
        """
        Türkiye tarımına özel 2024 FAO güncellenmiş Kc katsayıları
        Büyüme evreleri: başlangıç, gelişim, orta sezon, geç sezon
        
        Returns:
            dict: Detaylı bitki katsayıları ve büyüme süreleri
        """
        return {
            # Tahıllar - Türkiye'nin temel ürünleri
            'wheat': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.25,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 50, 'late': 30}
            },
            'buğday': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.25,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 50, 'late': 30}
            },
            'arpa': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.30,
                'duration_days': {'initial': 15, 'development': 20, 'mid': 45, 'late': 25}
            },
            'corn': {
                'initial': 0.3, 'development': 0.8, 'mid_season': 1.2, 'late_season': 0.35,
                'duration_days': {'initial': 20, 'development': 35, 'mid': 40, 'late': 25}
            },
            'mısır': {
                'initial': 0.3, 'development': 0.8, 'mid_season': 1.2, 'late_season': 0.35,
                'duration_days': {'initial': 20, 'development': 35, 'mid': 40, 'late': 25}
            },
            'pirinç': {
                'initial': 1.1, 'development': 1.15, 'mid_season': 1.2, 'late_season': 0.6,
                'duration_days': {'initial': 30, 'development': 30, 'mid': 60, 'late': 30}
            },
            
            # Endüstri bitkileri
            'cotton': {
                'initial': 0.35, 'development': 0.7, 'mid_season': 1.2, 'late_season': 0.65,
                'duration_days': {'initial': 30, 'development': 50, 'mid': 55, 'late': 45}
            },
            'pamuk': {
                'initial': 0.35, 'development': 0.7, 'mid_season': 1.2, 'late_season': 0.65,
                'duration_days': {'initial': 30, 'development': 50, 'mid': 55, 'late': 45}
            },
            'sunflower': {
                'initial': 0.35, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.35,
                'duration_days': {'initial': 25, 'development': 35, 'mid': 45, 'late': 25}
            },
            'ayçiçeği': {
                'initial': 0.35, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.35,
                'duration_days': {'initial': 25, 'development': 35, 'mid': 45, 'late': 25}
            },
            'şekerpancarı': {
                'initial': 0.35, 'development': 0.75, 'mid_season': 1.2, 'late_season': 0.7,
                'duration_days': {'initial': 25, 'development': 65, 'mid': 70, 'late': 50}
            },
            
            # Sebzeler - Sera ve açık alan
            'tomato': {
                'initial': 0.5, 'development': 0.8, 'mid_season': 1.15, 'late_season': 0.7,
                'duration_days': {'initial': 25, 'development': 35, 'mid': 45, 'late': 25}
            },
            'domates': {
                'initial': 0.5, 'development': 0.8, 'mid_season': 1.15, 'late_season': 0.7,
                'duration_days': {'initial': 25, 'development': 35, 'mid': 45, 'late': 25}
            },
            'biber': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.05, 'late_season': 0.8,
                'duration_days': {'initial': 25, 'development': 35, 'mid': 40, 'late': 20}
            },
            'patlıcan': {
                'initial': 0.3, 'development': 0.8, 'mid_season': 1.25, 'late_season': 0.75,
                'duration_days': {'initial': 30, 'development': 40, 'mid': 40, 'late': 25}
            },
            'salatalık': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.0, 'late_season': 0.75,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 35, 'late': 15}
            },
            'potato': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.75,
                'duration_days': {'initial': 25, 'development': 30, 'mid': 45, 'late': 25}
            },
            'patates': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.75,
                'duration_days': {'initial': 25, 'development': 30, 'mid': 45, 'late': 25}
            },
            'soğan': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.05, 'late_season': 0.75,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 70, 'late': 40}
            },
            'lahana': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.0, 'late_season': 0.95,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 50, 'late': 15}
            },
            'havuç': {
                'initial': 0.35, 'development': 0.7, 'mid_season': 1.1, 'late_season': 0.8,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 60, 'late': 20}
            },
            
            # Baklagiller
            'fasulye': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.35,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 35, 'late': 25}
            },
            'nohut': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.15, 'late_season': 0.35,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 35, 'late': 35}
            },
            'mercimek': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.1, 'late_season': 0.3,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 60, 'late': 40}
            },
            'soya': {
                'initial': 0.35, 'development': 0.75, 'mid_season': 1.15, 'late_season': 0.5,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 45, 'late': 25}
            },
            
            # Meyveler - Kışlık ve yazlık
            'kavun': {
                'initial': 0.15, 'development': 0.5, 'mid_season': 1.0, 'late_season': 0.8,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 30, 'late': 20}
            },
            'karpuz': {
                'initial': 0.15, 'development': 0.5, 'mid_season': 1.0, 'late_season': 0.75,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 30, 'late': 20}
            },
            'çilek': {
                'initial': 0.4, 'development': 0.6, 'mid_season': 0.85, 'late_season': 0.75,
                'duration_days': {'initial': 10, 'development': 20, 'mid': 30, 'late': 30}
            },
            
            # Ağaç meyveleri
            'olive': {
                'initial': 0.5, 'development': 0.65, 'mid_season': 0.7, 'late_season': 0.65,
                'duration_days': {'initial': 30, 'development': 90, 'mid': 60, 'late': 90}
            },
            'zeytin': {
                'initial': 0.5, 'development': 0.65, 'mid_season': 0.7, 'late_season': 0.65,
                'duration_days': {'initial': 30, 'development': 90, 'mid': 60, 'late': 90}
            },
            'üzüm': {
                'initial': 0.3, 'development': 0.5, 'mid_season': 0.7, 'late_season': 0.45,
                'duration_days': {'initial': 20, 'development': 40, 'mid': 120, 'late': 60}
            },
            'elma': {
                'initial': 0.45, 'development': 0.6, 'mid_season': 1.2, 'late_season': 0.8,
                'duration_days': {'initial': 20, 'development': 50, 'mid': 130, 'late': 30}
            },
            'armut': {
                'initial': 0.45, 'development': 0.6, 'mid_season': 1.15, 'late_season': 0.75,
                'duration_days': {'initial': 25, 'development': 40, 'mid': 120, 'late': 35}
            },
            'kiraz': {
                'initial': 0.3, 'development': 0.6, 'mid_season': 1.15, 'late_season': 0.6,
                'duration_days': {'initial': 20, 'development': 25, 'mid': 35, 'late': 20}
            },
            'şeftali': {
                'initial': 0.3, 'development': 0.65, 'mid_season': 1.15, 'late_season': 0.65,
                'duration_days': {'initial': 20, 'development': 35, 'mid': 50, 'late': 25}
            },
            'kayısı': {
                'initial': 0.3, 'development': 0.6, 'mid_season': 1.1, 'late_season': 0.6,
                'duration_days': {'initial': 20, 'development': 40, 'mid': 60, 'late': 30}
            },
            'fındık': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.05, 'late_season': 0.75,
                'duration_days': {'initial': 30, 'development': 50, 'mid': 60, 'late': 40}
            },
            'antepfıstığı': {
                'initial': 0.3, 'development': 0.5, 'mid_season': 1.0, 'late_season': 0.5,
                'duration_days': {'initial': 30, 'development': 60, 'mid': 90, 'late': 50}
            },
            'ceviz': {
                'initial': 0.4, 'development': 0.7, 'mid_season': 1.1, 'late_season': 0.6,
                'duration_days': {'initial': 20, 'development': 40, 'mid': 120, 'late': 50}
            },
            
            # Yem bitkileri
            'yonca': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.2, 'late_season': 1.0,
                'duration_days': {'initial': 10, 'development': 20, 'mid': 20, 'late': 10}
            },
            'korunga': {
                'initial': 0.3, 'development': 0.7, 'mid_season': 1.1, 'late_season': 0.8,
                'duration_days': {'initial': 10, 'development': 20, 'mid': 25, 'late': 10}
            },
            'fiğ': {
                'initial': 0.3, 'development': 0.6, 'mid_season': 1.05, 'late_season': 0.3,
                'duration_days': {'initial': 15, 'development': 25, 'mid': 35, 'late': 25}
            },
            
            # Turunçgiller
            'portakal': {
                'initial': 0.5, 'development': 0.65, 'mid_season': 1.1, 'late_season': 0.8,
                'duration_days': {'initial': 60, 'development': 90, 'mid': 120, 'late': 95}
            },
            'limon': {
                'initial': 0.5, 'development': 0.6, 'mid_season': 1.0, 'late_season': 0.75,
                'duration_days': {'initial': 60, 'development': 90, 'mid': 120, 'late': 95}
            },
            'mandalina': {
                'initial': 0.5, 'development': 0.65, 'mid_season': 1.05, 'late_season': 0.75,
                'duration_days': {'initial': 60, 'development': 90, 'mid': 120, 'late': 95}
            },
            
            # Aromatik bitkiler
            'lavanta': {
                'initial': 0.3, 'development': 0.5, 'mid_season': 0.7, 'late_season': 0.45,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 40, 'late': 120}
            },
            'nane': {
                'initial': 0.5, 'development': 0.8, 'mid_season': 1.15, 'late_season': 1.0,
                'duration_days': {'initial': 15, 'development': 20, 'mid': 25, 'late': 10}
            },
            'kekik': {
                'initial': 0.3, 'development': 0.5, 'mid_season': 0.7, 'late_season': 0.5,
                'duration_days': {'initial': 20, 'development': 30, 'mid': 60, 'late': 40}
            }
        }
    
    def calculate_stress_coefficient(self, crop_type, growth_stage, days_since_planting, 
                                   temperature=25, soil_salinity=2.0):
        """
        Bitki stress katsayısı (Ks) hesaplama
        
        Args:
            crop_type (str): Bitki türü
            growth_stage (str): Büyüme evresi
            days_since_planting (int): Ekimden geçen gün sayısı
            temperature (float): Ortalama sıcaklık
            soil_salinity (float): Toprak tuzluluğu (dS/m)
            
        Returns:
            float: Stress katsayısı (Ks)
        """
        kc_data = self.get_updated_kc_coefficients().get(crop_type, 
                                                        self.get_updated_kc_coefficients()['wheat'])
        
        # Fenolojik gelişim faktörü
        duration = kc_data['duration_days'].get(growth_stage, 30)
        stage_progress = min(1.0, days_since_planting / duration)
        phenology_factor = 0.8 + (stage_progress * 0.4)  # 0.8 - 1.2 arası
        
        # Sıcaklık stress faktörü - Türkiye bitkileri için genişletilmiş
        if crop_type in ['tomato', 'domates', 'potato', 'patates', 'biber', 'patlıcan', 'salatalık', 'lahana', 'ıspanak', 'arpa', 'çavdar']:
            # Serin iklim bitkileri (15-25°C optimum)
            if temperature > 30:
                temp_stress = 0.7
            elif temperature > 25:
                temp_stress = 0.85
            elif temperature < 10:
                temp_stress = 0.6
            else:
                temp_stress = 1.0
        elif crop_type in ['cotton', 'pamuk', 'corn', 'mısır', 'sunflower', 'ayçiçeği', 'kavun', 'karpuz', 'susam', 'şekerpancarı']:
            # Sıcak iklim bitkileri (20-35°C optimum)
            if temperature > 40:
                temp_stress = 0.75
            elif temperature > 35:
                temp_stress = 0.9
            elif temperature < 15:
                temp_stress = 0.7
            else:
                temp_stress = 1.0
        elif crop_type in ['olive', 'zeytin', 'üzüm', 'elma', 'armut', 'kiraz', 'şeftali', 'kayısı', 'fındık', 'ceviz', 'antepfıstığı']:
            # Ağaç meyveleri (10-30°C optimum)
            if temperature > 35:
                temp_stress = 0.75
            elif temperature > 30:
                temp_stress = 0.9
            elif temperature < 5:
                temp_stress = 0.5
            elif temperature < 10:
                temp_stress = 0.7
            else:
                temp_stress = 1.0
        elif crop_type in ['portakal', 'limon', 'mandalina', 'greyfurt']:
            # Turunçgiller (15-30°C optimum)
            if temperature > 35:
                temp_stress = 0.8
            elif temperature > 30:
                temp_stress = 0.9
            elif temperature < 10:
                temp_stress = 0.6
            elif temperature < 15:
                temp_stress = 0.8
            else:
                temp_stress = 1.0
        elif crop_type in ['pirinç']:
            # Tropik bitkiler (20-35°C optimum)
            if temperature > 38:
                temp_stress = 0.8
            elif temperature > 35:
                temp_stress = 0.95
            elif temperature < 18:
                temp_stress = 0.7
            else:
                temp_stress = 1.0
        elif crop_type in ['lavanta', 'kekik', 'biberiye', 'adaçayı']:
            # Aromatik bitkiler (18-28°C optimum, kurak dirençli)
            if temperature > 35:
                temp_stress = 0.9  # Daha dirençli
            elif temperature > 30:
                temp_stress = 0.95
            elif temperature < 5:
                temp_stress = 0.6
            else:
                temp_stress = 1.0
        else:
            # Orta iklim bitkileri (wheat, buğday, vs. - 15-25°C optimum)
            if temperature > 32:
                temp_stress = 0.8
            elif temperature < 12:
                temp_stress = 0.75
            else:
                temp_stress = 1.0
        
        # Tuzluluk stress faktörü
        if soil_salinity > 4.0:
            salinity_stress = 0.7  # Yüksek tuzluluk
        elif soil_salinity > 2.5:
            salinity_stress = 0.85 # Orta tuzluluk
        elif soil_salinity < 1.0:
            salinity_stress = 1.0  # Düşük tuzluluk
        else:
            salinity_stress = 0.95 # Hafif tuzluluk
        
        # Büyüme evresi düzeltmesi
        stage_factors = {
            'initial': 0.9,      # Başlangıç evresi
            'development': 1.1,  # Gelişim evresi (yüksek ihtiyaç)
            'mid_season': 1.0,   # Orta sezon
            'late_season': 0.8   # Son evre
        }
        
        stage_factor = stage_factors.get(growth_stage, 1.0)
        
        # Entegre stress katsayısı
        ks = phenology_factor * temp_stress * salinity_stress * stage_factor
        
        return round(max(0.5, min(1.3, ks)), 3)
    
    def smart_irrigation_calculation(self, sensor_data, crop_data, field_data, location_data=None):
        """
        2024 teknolojisi ile akıllı sulama hesaplama
        
        Args:
            sensor_data (dict): Sensör verileri (temp, humidity, wind_speed, etc.)
            crop_data (dict): Bitki verileri (type, stage, planting_date)
            field_data (dict): Tarla verileri (area, soil_type, moisture)
            location_data (dict): Konum verileri (region, altitude)
            
        Returns:
            dict: Detaylı sulama hesaplama sonuçları
        """
        try:
            # 1. Temel ET0 hesaplama
            et0 = self.calculate_et0_penman_monteith(
                temperature=sensor_data.get('temperature', 25),
                humidity=sensor_data.get('humidity', 60),
                wind_speed=sensor_data.get('wind_speed', 5),
                solar_radiation=sensor_data.get('solar_radiation', 20),
                altitude=location_data.get('altitude', 500) if location_data else 500
            )
            
            # 2. Güncellenmiş Kc katsayısı
            crop_type = crop_data.get('type', 'wheat')
            growth_stage = crop_data.get('stage', 'mid_season')
            kc_coefficients = self.get_updated_kc_coefficients()
            kc = kc_coefficients.get(crop_type, kc_coefficients['wheat']).get(growth_stage, 1.0)
            
            # 3. İklim düzeltme faktörü
            region = location_data.get('region', 'mediterranean') if location_data else 'mediterranean'
            climate_factor = self.calculate_climate_adjustment(
                temperature=sensor_data.get('temperature', 25),
                humidity=sensor_data.get('humidity', 60),
                wind_speed=sensor_data.get('wind_speed', 5),
                region=region
            )
            
            # 4. Stress katsayısı
            days_since_planting = crop_data.get('days_since_planting', 30)
            stress_factor = self.calculate_stress_coefficient(
                crop_type=crop_type,
                growth_stage=growth_stage,
                days_since_planting=days_since_planting,
                temperature=sensor_data.get('temperature', 25),
                soil_salinity=field_data.get('soil_salinity', 2.0)
            )
            
            # 5. Düzeltilmiş ETc hesaplama
            etc_base = et0 * kc
            etc_adjusted = etc_base * climate_factor * stress_factor
            
            # 6. Alan bazlı su ihtiyacı
            field_area = field_data.get('area', 1000)
            irrigation_efficiency = field_data.get('irrigation_efficiency', 0.8)
            
            daily_water_need_liters = etc_adjusted * field_area
            actual_water_need = daily_water_need_liters / irrigation_efficiency
            water_need_m3 = actual_water_need / 1000
            
            # 7. Toprak su dengesi düzeltmesi
            soil_moisture = field_data.get('moisture', 50)
            soil_type = field_data.get('soil_type', 'loam')
            field_capacity = field_data.get('field_capacity', 70)
            wilting_point = field_data.get('wilting_point', 25)
            
            soil_adjusted_water = self.soil_moisture_adjustment(
                base_water_need=actual_water_need,
                current_moisture=soil_moisture,
                field_capacity=field_capacity,
                wilting_point=wilting_point,
                soil_type=soil_type
            )
            
            final_water_need_m3 = soil_adjusted_water / 1000
            
            # 8. Detaylı sonuç paketi
            return {
                'et0_mm_day': round(et0, 2),
                'kc_coefficient': round(kc, 3),
                'etc_base_mm_day': round(etc_base, 2),
                'etc_adjusted_mm_day': round(etc_adjusted, 2),
                'daily_water_need_liters': round(daily_water_need_liters, 1),
                'actual_water_need_liters': round(actual_water_need, 1),
                'soil_adjusted_water_liters': round(soil_adjusted_water, 1),
                'water_need_m3': round(water_need_m3, 3),
                'final_water_need_m3': round(final_water_need_m3, 3),
                'weekly_water_need_m3': round(final_water_need_m3 * 7, 2),
                'factors': {
                    'climate_factor': climate_factor,
                    'stress_factor': stress_factor,
                    'irrigation_efficiency': irrigation_efficiency,
                    'soil_adjustment_ratio': round(soil_adjusted_water / actual_water_need, 3)
                },
                'analysis': {
                    'crop_type': crop_type,
                    'growth_stage': growth_stage,
                    'soil_type': soil_type,
                    'field_area_m2': field_area,
                    'region': region
                }
            }
            
        except Exception as e:
            print(f"Akıllı sulama hesaplama hatası: {e}")
            # Fallback olarak basit hesaplama
            return self.calculate_crop_water_requirement(
                et0=self.calculate_et0_simple(
                    sensor_data.get('temperature', 25),
                    sensor_data.get('humidity', 60), 
                    sensor_data.get('wind_speed', 5)
                ),
                kc_coefficient=1.0,
                field_area=field_data.get('area', 1000)
            )
    
    def generate_recommendations(self, calculation_result, soil_moisture, field_area=1000):
        """
        Sulama önerileri oluştur - FAO ve TAGEM verilerine dayalı
        
        L/m² Aralıkları (FAO Irrigation and Drainage Paper 56 referansı):
        - 0-1 L/m²: Minimal ihtiyaç (yağmur sonrası, nemli koşullar)
        - 1-3 L/m²: Düşük ihtiyaç (hafif kurak koşullar)
        - 3-6 L/m²: Normal ihtiyaç (orta kurak koşullar)
        - 6-10 L/m²: Yüksek ihtiyaç (kurak koşullar)
        - 10+ L/m²: Çok yüksek ihtiyaç (aşırı kurak koşullar, yaz ortası)
        """
        recommendations = []
        
        water_need_m3 = calculation_result['water_need_m3']
        daily_water_liters = calculation_result['daily_water_need_liters']
        
        # Alan başına su ihtiyacı hesapla (L/m²)
        water_per_m2 = daily_water_liters / field_area if field_area > 0 else 0
        
        # FAO referanslı eşikler (mm/gün = L/m²)
        if water_per_m2 < 1:
            recommendations.append("✅ Minimal sulama ihtiyacı - Yağışlı/nemli koşullar (0-1 L/m²)")
        elif water_per_m2 < 3:
            recommendations.append("🟡 Düşük sulama ihtiyacı - Hafif kurak koşullar (1-3 L/m²)")
        elif water_per_m2 < 6:
            recommendations.append("🟠 Normal sulama ihtiyacı - Standart koşullar (3-6 L/m²)")
        elif water_per_m2 < 10:
            recommendations.append("🔶 Yüksek sulama ihtiyacı - Kurak koşullar (6-10 L/m²)")
        else:
            recommendations.append("🔴 Çok yüksek sulama ihtiyacı - Aşırı kurak koşullar (10+ L/m²)")
        
        # Toprak nemi durumu (Tarımsal standartlar)
        if soil_moisture < 15:
            recommendations.append("🚨 Toprak çok kuru! Acil sulama gerekli (Solma noktası)")
        elif soil_moisture < 25:
            recommendations.append("⚠️ Toprak nemi kritik düşük (Stres başlangıcı)")
        elif soil_moisture < 40:
            recommendations.append("📋 Toprak nemi düşük (Sulama önerilen seviye)")
        elif soil_moisture >= 40 and soil_moisture <= 70:
            recommendations.append("✅ Toprak nemi ideal aralıkta (Optimum nem)")
        elif soil_moisture > 70 and soil_moisture <= 85:
            recommendations.append("💧 Toprak nemli (Sulama aralığını uzatın)")
        else:
            recommendations.append("🌊 Toprak çok nemli (Sulama yapmayın - drenaj sorunu)")
        
        # Buharlaşma değerlendirmesi (ETc mm/gün)
        etc_mm = calculation_result.get('etc_mm_day', 0)
        if etc_mm > 10:
            recommendations.append("🌡️ Çok yüksek buharlaşma - Gece/sabah erken sulayın")
        elif etc_mm > 7:
            recommendations.append("🌤️ Yüksek buharlaşma - Sabah erken veya akşam sulayın")
        elif etc_mm < 2:
            recommendations.append("�️ Düşük buharlaşma - Sulama sıklığını azaltabilirsiniz")
        
        # Pratik sulama önerileri
        if water_need_m3 > 15:
            recommendations.append("⏰ Büyük hacim - Sulama süresini 3-4 seansta bölün")
        elif water_need_m3 > 8:
            recommendations.append("⏰ Sulama süresini 2 seansta yapın")
        
        # Koşul bazlı öneriler
        if soil_moisture < 40 and etc_mm > 6:
            recommendations.append("🔄 Günlük sulama önerisi (Kuru toprak + yüksek buharlaşma)")
        elif soil_moisture > 60 and etc_mm < 4:
            recommendations.append("📅 2-3 günde bir sulama yeterli (Nemli toprak + düşük buharlaşma)")
        elif soil_moisture < 30 and etc_mm > 8:
            recommendations.append("🚨 Acil günde 2 kez sulama (Kritik kuraklık)")
        
        # Verimlilik ve maliyet uyarıları
        daily_cost = water_need_m3 * 2.5
        if daily_cost > 200:
            recommendations.append(f"💰 Çok yüksek günlük maliyet: {daily_cost:.0f} TL - Sistem verimliliğini kontrol edin")
        elif daily_cost > 100:
            recommendations.append(f"💰 Yüksek günlük maliyet: {daily_cost:.0f} TL - Damla sulama düşünün")
        
        # Alan büyüklüğü önerileri
        if field_area > 50000:  # 5 hektar+
            recommendations.append("🚜 Büyük alan - Otomatik sulama sistemi önerilir")
        elif field_area < 500:  # 500 m² altı
            recommendations.append("🏡 Küçük alan - Manuel sulama yeterli olabilir")
        
        return recommendations
    
    def calculate_irrigation(self, crop_type, planting_date, field_area, 
                           irrigation_system, soil_type, irrigation_frequency,
                           flow_rate=10.0, location=None, latitude=None, longitude=None,
                           manual_sensors=None, use_manual_weather=False):
        """
        Ana sulama hesaplama fonksiyonu
        
        Args:
            crop_type (str): Bitki türü
            planting_date (str): Ekim tarihi
            field_area (float): Alan (m²)
            irrigation_system (str): Sulama sistemi
            soil_type (str): Toprak türü
            irrigation_frequency (int): Sulama sıklığı
            flow_rate (float): Akış hızı (L/s) - varsayılan 10 L/s
            location (str): Konum adı
            latitude (float): Enlem
            longitude (float): Boylam
            manual_sensors (dict): Manuel sensör verileri
            use_manual_weather (bool): Manuel hava durumu kullan
            
        Returns:
            dict: Hesaplama sonuçları
        """
        try:
            from utils.weather_api import WeatherAPI
            
            # Şehir verilerini kontrol et ve koordinatları al
            final_latitude = latitude
            final_longitude = longitude
            city_data = None
            
            if location and not latitude:
                # Şehir adı verilmiş ama koordinat yok - TurkeyData'dan al
                city_data = TurkeyData.get_city_data(location)
                if city_data:
                    final_latitude = city_data['latitude']
                    final_longitude = city_data['longitude']
                    print(f"🏙️ {location} şehri için koordinatlar: {final_latitude}, {final_longitude}")
                else:
                    print(f"⚠️ {location} şehri bulunamadı, varsayılan koordinatlar kullanılıyor")
                    final_latitude = 39.9334  # Ankara varsayılan
                    final_longitude = 32.8597
            elif not latitude:
                # Hiçbir konum bilgisi yok - Ankara varsayılan
                final_latitude = 39.9334
                final_longitude = 32.8597
                print("📍 Varsayılan konum: Ankara")
            
            # Toprak verilerini al
            soil_data = TurkeyData.get_soil_data(soil_type)
            if soil_data:
                print(f"🌱 Toprak tipi: {soil_data['name_tr']} - Verim: {soil_data['irrigation_efficiency']}")
            else:
                print(f"⚠️ {soil_type} toprak tipi bulunamadı, varsayılan kullanılıyor")
            
            # Hava durumu verilerini al
            weather_api = WeatherAPI()
            
            if use_manual_weather and manual_sensors:
                # Manuel sensör verilerini kullan
                print(f"🎛️ Manuel hava durumu kullanılıyor: {manual_sensors}")
                weather_data = {
                    'temperature': manual_sensors.get('temperature', 25),
                    'humidity': manual_sensors.get('humidity', 60),
                    'wind_speed': manual_sensors.get('wind_speed', 5),
                    'solar_radiation': manual_sensors.get('light_intensity', 70) * 0.3  # Işık -> radyasyon dönüşümü
                }
                print(f"🌤️ Manuel hava durumu verisi: {weather_data}")
            else:
                # API'den hava durumu al
                print(f"🌐 API hava durumu kullanılıyor")
                weather_data = weather_api.get_current_weather(final_latitude, final_longitude)
                print(f"🌤️ API hava durumu verisi: {weather_data}")
            
            # ET0 hesapla
            et0 = self.calculate_et0_penman_monteith(
                temperature=weather_data['temperature'],
                humidity=weather_data['humidity'],
                wind_speed=weather_data['wind_speed'],
                solar_radiation=weather_data['solar_radiation']
            )
            print(f"🌡️ ET0 hesaplama: T={weather_data['temperature']}°C, H={weather_data['humidity']}%, W={weather_data['wind_speed']}km/h -> ET0={et0:.2f} mm/gün")
            
            # Bitki katsayısını al
            kc = self.get_crop_coefficient(crop_type, planting_date)
            print(f"🌾 Bitki katsayısı (Kc): {kc}")
            
            # ETc hesapla
            etc = et0 * kc
            print(f"💧 ETc hesaplama: {et0:.2f} × {kc} = {etc:.2f} mm/gün")
            
            # Su ihtiyacını hesapla - Toprak tipi ile
            water_requirement = self.calculate_crop_water_requirement(
                et0=et0, 
                kc_coefficient=kc, 
                field_area=field_area,
                soil_type=soil_type
            )
            
            # Sulama zamanlaması - Manuel akış hızını kullan
            irrigation_schedule = self.calculate_irrigation_schedule(
                water_requirement['water_need_m3'],
                flow_rate,  # Manuel olarak belirlenen akış hızı (L/s)
                irrigation_frequency
            )
            
            # Sonuçları hazırla
            result = {
                'et0': round(et0, 2),
                'etc': round(etc, 2),
                'irrigation_need': round(etc, 2),
                'irrigation_time': round(irrigation_schedule['duration_minutes'], 1),
                'water_volume': round(water_requirement['water_need_m3'], 2),
                'temperature': weather_data['temperature'],
                'humidity': weather_data['humidity'],
                'wind_speed': weather_data['wind_speed'],
                'daily_cost': round(water_requirement['water_need_m3'] * 2.5, 2),  # 2.5 TL/m³
                'sessions_per_day': irrigation_schedule['sessions_per_day'],
                'recommendations': ["Sistem çalışıyor"]
            }
            
            return result
            
        except Exception as e:
            print(f"❌ Sulama hesaplama hatası: {str(e)}")
            # Varsayılan değerler döndür
            return {
                'et0': 5.0,
                'etc': 7.5,
                'irrigation_need': 7.5,
                'irrigation_time': 30.0,
                'water_volume': 1.0,
                'temperature': 25,
                'humidity': 60,
                'wind_speed': 5,
                'daily_cost': 2.5,
                'sessions_per_day': 2,
                'recommendations': ["Hesaplama sırasında hata oluştu"]
            }
    
    def get_system_flow_rate(self, irrigation_system, field_area):
        """Sulama sistemi debisini hesapla"""
        # Basit debi hesabı
        if irrigation_system == 'damlama':
            return field_area * 0.5 / 3600  # L/s
        elif irrigation_system == 'sprinkler':
            return field_area * 1.0 / 3600  # L/s
        else:
            return field_area * 0.3 / 3600  # L/s
    
    def get_crop_coefficient(self, crop_type, planting_date):
        """
        Bitki katsayısını hesapla
        
        Args:
            crop_type (str): Bitki türü
            planting_date (str): Ekim tarihi
            
        Returns:
            float: Kc katsayısı
        """
        from datetime import datetime
        
        # Türkiye tarımına özel genişletilmiş Kc değerleri (FAO 56'ya göre)
        crop_kc_values = {
            # Tahıllar - Türkiye'nin temel ürünleri
            'buğday': 1.15,
            'arpa': 1.15,
            'çavdar': 1.10,
            'yulaf': 1.15,
            'pirinç': 1.20,
            'mısır': 1.20,
            'sorgum': 1.10,
            'darı': 1.00,
            
            # Baklagiller - Protein kaynakları
            'mercimek': 1.10,
            'nohut': 1.15,
            'fasulye': 1.15,
            'soya': 1.15,
            'bezelye': 1.15,
            'börülce': 1.05,
            'bakla': 1.15,
            'fiğ': 1.05,
            'korunga': 1.10,
            
            # Endüstri bitkileri
            'pamuk': 1.15,
            'ayçiçeği': 1.25,
            'şekerpancarı': 1.20,
            'şekerkamışı': 1.25,
            'susam': 1.10,
            'haşhaş': 1.15,
            'tütün': 1.20,
            'kenevir': 1.15,
            'kolza': 1.15,
            'aspir': 1.20,
            
            # Sebzeler - Sera ve açık alan
            'domates': 1.15,
            'biber': 1.05,
            'patlıcan': 1.25,
            'salatalık': 1.00,
            'kabak': 1.00,
            'barbunya': 1.15,
            'bamya': 1.15,
            'lahana': 1.00,
            'karnabahar': 1.05,
            'brokoli': 1.05,
            'marul': 1.00,
            'ıspanak': 0.95,
            'roka': 0.90,
            'maydanoz': 1.00,
            'dereotu': 0.95,
            'soğan': 1.05,
            'sarımsak': 1.00,
            'pırasa': 1.00,
            'havuç': 1.10,
            'turp': 0.90,
            'pancar': 1.15,
            'patates': 1.15,
            'tatlıpatates': 1.15,
            'enginar': 1.00,
            'kereviz': 1.15,
            'rezene': 1.05,
            
            # Meyveler - Kışlık ve yazlık
            'kavun': 1.00,
            'karpuz': 1.00,
            'çilek': 0.85,
            'ahududu': 0.95,
            'böğürtlen': 1.00,
            'üzüm': 0.70,
            'incir': 1.15,
            'nar': 1.00,
            'ayva': 1.15,
            'elma': 1.20,
            'armut': 1.15,
            'kiraz': 1.15,
            'vişne': 1.10,
            'erik': 1.10,
            'şeftali': 1.15,
            'kayısı': 1.10,
            'badem': 1.05,
            'ceviz': 1.10,
            'fındık': 1.05,
            'antepfıstığı': 1.00,
            'kestane': 1.15,
            'portakal': 1.10,
            'limon': 1.00,
            'mandalina': 1.05,
            'greyfurt': 1.15,
            'zeytin': 0.70,
            'avokado': 0.75,
            'kivi': 1.05,
            'hurma': 1.00,
            
            # Yem bitkileri - Hayvancılık
            'yonca': 1.20,
            'korunga': 1.10,
            'fiğ': 1.05,
            'üçgül': 1.15,
            'çayır': 1.00,
            'mera': 0.85,
            'sorgum_yem': 1.05,
            'mısır_silaj': 1.15,
            'tritikale': 1.10,
            
            # Aromatik ve tıbbi bitkiler
            'lavanta': 0.70,
            'biberiye': 0.70,
            'adaçayı': 0.75,
            'kekik': 0.70,
            'nane': 1.15,
            'melisa': 1.00,
            'papatya': 0.85,
            'çiçekbabası': 0.80,
            'ekinezya': 0.90,
            'rezene': 1.05,
            'kimyon': 0.95,
            'kişniş': 1.00,
            'anason': 0.95,
            
            # Çiçek ve süs bitkileri
            'gül': 1.00,
            'karanfil': 0.95,
            'lale': 0.90,
            'sümbül': 0.95,
            'gladyol': 1.00,
            'dalya': 1.05,
            'kasımpatı': 0.85,
            'petunya': 0.95,
            'begonya': 1.00,
            
            # Orman ağaçları
            'çam': 0.90,
            'karaçam': 0.85,
            'sarıçam': 0.90,
            'kızılçam': 0.85,
            'göknar': 1.00,
            'ladin': 1.05,
            'sedir': 0.95,
            'kayın': 1.10,
            'meşe': 1.05,
            'kavak': 1.20,
            'söğüt': 1.15,
            'akasya': 0.95,
            'okaliptüs': 1.00
        }
        
        # Varsayılan Kc değeri
        base_kc = crop_kc_values.get(crop_type, 1.0)
        
        # Büyüme dönemine göre ayarlama (basit)
        try:
            plant_date = datetime.strptime(planting_date, '%Y-%m-%d')
            days_since_planting = (datetime.now() - plant_date).days
            
            if days_since_planting < 30:  # İlk dönem
                return base_kc * 0.4
            elif days_since_planting < 60:  # Gelişme dönemi
                return base_kc * 0.7
            elif days_since_planting < 120:  # Orta dönem
                return base_kc * 1.0
            else:  # Geç dönem
                return base_kc * 0.8
                
        except:
            return base_kc
