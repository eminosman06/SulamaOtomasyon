from config import Config

class CropDatabase:
    """
    Bitki veritabanı ve katsayıları yönetimi
    TAGEM suET ve FAO verilerine dayalı
    """
    
    def __init__(self):
        self.crops = Config.CROP_COEFFICIENTS
        
        # Büyüme dönemleri ve süreleri (gün)
        self.growth_periods = {
            'wheat': {
                'initial': 15,
                'development': 25,
                'mid_season': 50,
                'late_season': 30
            },
            'corn': {
                'initial': 20,
                'development': 35,
                'mid_season': 40,
                'late_season': 30
            },
            'tomato': {
                'initial': 30,
                'development': 40,
                'mid_season': 45,
                'late_season': 30
            },
            'potato': {
                'initial': 25,
                'development': 30,
                'mid_season': 30,
                'late_season': 30
            },
            'rice': {
                'initial': 30,
                'development': 30,
                'mid_season': 60,
                'late_season': 30
            }
        }
        
        # Bitki bilgileri - Türkiye tarımına özel genişletilmiş veritabanı
        self.crop_info = {
            # Tahıllar
            'wheat': {
                'name_tr': 'Buğday', 'scientific_name': 'Triticum aestivum',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 35,
                'optimal_moisture': 70, 'root_depth': 1.5, 'planting_season': 'autumn'
            },
            'buğday': {
                'name_tr': 'Buğday', 'scientific_name': 'Triticum aestivum',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 35,
                'optimal_moisture': 70, 'root_depth': 1.5, 'planting_season': 'autumn'
            },
            'arpa': {
                'name_tr': 'Arpa', 'scientific_name': 'Hordeum vulgare',
                'optimal_temp': 18, 'min_temp': 3, 'max_temp': 32,
                'optimal_moisture': 65, 'root_depth': 1.2, 'planting_season': 'autumn'
            },
            'corn': {
                'name_tr': 'Mısır', 'scientific_name': 'Zea mays',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 40,
                'optimal_moisture': 65, 'root_depth': 1.2, 'planting_season': 'spring'
            },
            'mısır': {
                'name_tr': 'Mısır', 'scientific_name': 'Zea mays',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 40,
                'optimal_moisture': 65, 'root_depth': 1.2, 'planting_season': 'spring'
            },
            'pirinç': {
                'name_tr': 'Pirinç', 'scientific_name': 'Oryza sativa',
                'optimal_temp': 25, 'min_temp': 20, 'max_temp': 35,
                'optimal_moisture': 85, 'root_depth': 0.5, 'planting_season': 'spring'
            },
            
            # Sebzeler
            'tomato': {
                'name_tr': 'Domates', 'scientific_name': 'Solanum lycopersicum',
                'optimal_temp': 22, 'min_temp': 15, 'max_temp': 30,
                'optimal_moisture': 75, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'domates': {
                'name_tr': 'Domates', 'scientific_name': 'Solanum lycopersicum',
                'optimal_temp': 22, 'min_temp': 15, 'max_temp': 30,
                'optimal_moisture': 75, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'biber': {
                'name_tr': 'Biber', 'scientific_name': 'Capsicum annuum',
                'optimal_temp': 24, 'min_temp': 16, 'max_temp': 32,
                'optimal_moisture': 70, 'root_depth': 0.6, 'planting_season': 'spring'
            },
            'patlıcan': {
                'name_tr': 'Patlıcan', 'scientific_name': 'Solanum melongena',
                'optimal_temp': 26, 'min_temp': 18, 'max_temp': 35,
                'optimal_moisture': 75, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'salatalık': {
                'name_tr': 'Salatalık', 'scientific_name': 'Cucumis sativus',
                'optimal_temp': 24, 'min_temp': 15, 'max_temp': 32,
                'optimal_moisture': 80, 'root_depth': 0.7, 'planting_season': 'spring'
            },
            'potato': {
                'name_tr': 'Patates', 'scientific_name': 'Solanum tuberosum',
                'optimal_temp': 18, 'min_temp': 7, 'max_temp': 25,
                'optimal_moisture': 70, 'root_depth': 0.6, 'planting_season': 'spring'
            },
            'patates': {
                'name_tr': 'Patates', 'scientific_name': 'Solanum tuberosum',
                'optimal_temp': 18, 'min_temp': 7, 'max_temp': 25,
                'optimal_moisture': 70, 'root_depth': 0.6, 'planting_season': 'spring'
            },
            'soğan': {
                'name_tr': 'Soğan', 'scientific_name': 'Allium cepa',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 30,
                'optimal_moisture': 65, 'root_depth': 0.4, 'planting_season': 'autumn'
            },
            'lahana': {
                'name_tr': 'Lahana', 'scientific_name': 'Brassica oleracea',
                'optimal_temp': 18, 'min_temp': 5, 'max_temp': 25,
                'optimal_moisture': 75, 'root_depth': 0.5, 'planting_season': 'autumn'
            },
            'havuç': {
                'name_tr': 'Havuç', 'scientific_name': 'Daucus carota',
                'optimal_temp': 20, 'min_temp': 8, 'max_temp': 28,
                'optimal_moisture': 70, 'root_depth': 0.6, 'planting_season': 'spring'
            },
            
            # Baklagiller
            'fasulye': {
                'name_tr': 'Fasulye', 'scientific_name': 'Phaseolus vulgaris',
                'optimal_temp': 22, 'min_temp': 12, 'max_temp': 30,
                'optimal_moisture': 70, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'nohut': {
                'name_tr': 'Nohut', 'scientific_name': 'Cicer arietinum',
                'optimal_temp': 20, 'min_temp': 10, 'max_temp': 30,
                'optimal_moisture': 60, 'root_depth': 1.0, 'planting_season': 'spring'
            },
            'mercimek': {
                'name_tr': 'Mercimek', 'scientific_name': 'Lens culinaris',
                'optimal_temp': 18, 'min_temp': 5, 'max_temp': 28,
                'optimal_moisture': 65, 'root_depth': 0.8, 'planting_season': 'autumn'
            },
            'soya': {
                'name_tr': 'Soya', 'scientific_name': 'Glycine max',
                'optimal_temp': 25, 'min_temp': 15, 'max_temp': 35,
                'optimal_moisture': 70, 'root_depth': 1.2, 'planting_season': 'spring'
            },
            
            # Endüstri bitkileri
            'cotton': {
                'name_tr': 'Pamuk', 'scientific_name': 'Gossypium hirsutum',
                'optimal_temp': 28, 'min_temp': 15, 'max_temp': 40,
                'optimal_moisture': 60, 'root_depth': 1.5, 'planting_season': 'spring'
            },
            'pamuk': {
                'name_tr': 'Pamuk', 'scientific_name': 'Gossypium hirsutum',
                'optimal_temp': 28, 'min_temp': 15, 'max_temp': 40,
                'optimal_moisture': 60, 'root_depth': 1.5, 'planting_season': 'spring'
            },
            'sunflower': {
                'name_tr': 'Ayçiçeği', 'scientific_name': 'Helianthus annuus',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 35,
                'optimal_moisture': 65, 'root_depth': 1.8, 'planting_season': 'spring'
            },
            'ayçiçeği': {
                'name_tr': 'Ayçiçeği', 'scientific_name': 'Helianthus annuus',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 35,
                'optimal_moisture': 65, 'root_depth': 1.8, 'planting_season': 'spring'
            },
            'şekerpancarı': {
                'name_tr': 'Şeker Pancarı', 'scientific_name': 'Beta vulgaris',
                'optimal_temp': 20, 'min_temp': 8, 'max_temp': 28,
                'optimal_moisture': 75, 'root_depth': 1.2, 'planting_season': 'spring'
            },
            
            # Meyveler
            'kavun': {
                'name_tr': 'Kavun', 'scientific_name': 'Cucumis melo',
                'optimal_temp': 28, 'min_temp': 18, 'max_temp': 35,
                'optimal_moisture': 70, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'karpuz': {
                'name_tr': 'Karpuz', 'scientific_name': 'Citrullus lanatus',
                'optimal_temp': 30, 'min_temp': 20, 'max_temp': 38,
                'optimal_moisture': 65, 'root_depth': 1.0, 'planting_season': 'spring'
            },
            'çilek': {
                'name_tr': 'Çilek', 'scientific_name': 'Fragaria × ananassa',
                'optimal_temp': 20, 'min_temp': 10, 'max_temp': 28,
                'optimal_moisture': 80, 'root_depth': 0.3, 'planting_season': 'spring'
            },
            
            # Ağaç meyveleri
            'üzüm': {
                'name_tr': 'Üzüm', 'scientific_name': 'Vitis vinifera',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 35,
                'optimal_moisture': 60, 'root_depth': 2.0, 'planting_season': 'spring'
            },
            'elma': {
                'name_tr': 'Elma', 'scientific_name': 'Malus domestica',
                'optimal_temp': 22, 'min_temp': 5, 'max_temp': 30,
                'optimal_moisture': 70, 'root_depth': 2.5, 'planting_season': 'winter'
            },
            'kiraz': {
                'name_tr': 'Kiraz', 'scientific_name': 'Prunus avium',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 28,
                'optimal_moisture': 75, 'root_depth': 1.8, 'planting_season': 'winter'
            },
            'şeftali': {
                'name_tr': 'Şeftali', 'scientific_name': 'Prunus persica',
                'optimal_temp': 24, 'min_temp': 8, 'max_temp': 32,
                'optimal_moisture': 70, 'root_depth': 1.5, 'planting_season': 'winter'
            },
            'fındık': {
                'name_tr': 'Fındık', 'scientific_name': 'Corylus avellana',
                'optimal_temp': 18, 'min_temp': 5, 'max_temp': 25,
                'optimal_moisture': 75, 'root_depth': 1.2, 'planting_season': 'winter'
            },
            'antepfıstığı': {
                'name_tr': 'Antep Fıstığı', 'scientific_name': 'Pistacia vera',
                'optimal_temp': 25, 'min_temp': 10, 'max_temp': 40,
                'optimal_moisture': 50, 'root_depth': 3.0, 'planting_season': 'winter'
            },
            
            # Turunçgiller
            'portakal': {
                'name_tr': 'Portakal', 'scientific_name': 'Citrus × sinensis',
                'optimal_temp': 25, 'min_temp': 15, 'max_temp': 35,
                'optimal_moisture': 70, 'root_depth': 1.5, 'planting_season': 'spring'
            },
            'limon': {
                'name_tr': 'Limon', 'scientific_name': 'Citrus limon',
                'optimal_temp': 24, 'min_temp': 13, 'max_temp': 32,
                'optimal_moisture': 68, 'root_depth': 1.3, 'planting_season': 'spring'
            },
            
            # Yem bitkileri
            'yonca': {
                'name_tr': 'Yonca', 'scientific_name': 'Medicago sativa',
                'optimal_temp': 22, 'min_temp': 5, 'max_temp': 30,
                'optimal_moisture': 75, 'root_depth': 2.0, 'planting_season': 'spring'
            },
            'korunga': {
                'name_tr': 'Korunga', 'scientific_name': 'Onobrychis viciifolia',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 28,
                'optimal_moisture': 70, 'root_depth': 1.5, 'planting_season': 'spring'
            },
            
            # Aromatik bitkiler
            'lavanta': {
                'name_tr': 'Lavanta', 'scientific_name': 'Lavandula angustifolia',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 30,
                'optimal_moisture': 50, 'root_depth': 0.8, 'planting_season': 'spring'
            },
            'kekik': {
                'name_tr': 'Kekik', 'scientific_name': 'Thymus vulgaris',
                'optimal_temp': 22, 'min_temp': 10, 'max_temp': 30,
                'optimal_moisture': 55, 'root_depth': 0.5, 'planting_season': 'spring'
            },
            'nane': {
                'name_tr': 'Nane', 'scientific_name': 'Mentha',
                'optimal_temp': 20, 'min_temp': 10, 'max_temp': 28,
                'optimal_moisture': 80, 'root_depth': 0.4, 'planting_season': 'spring'
            },
            
            # Zeytin
            'olive': {
                'name_tr': 'Zeytin', 'scientific_name': 'Olea europaea',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 35,
                'optimal_moisture': 55, 'root_depth': 2.5, 'planting_season': 'spring'
            },
            'zeytin': {
                'name_tr': 'Zeytin', 'scientific_name': 'Olea europaea',
                'optimal_temp': 20, 'min_temp': 5, 'max_temp': 35,
                'optimal_moisture': 55, 'root_depth': 2.5, 'planting_season': 'spring'
            }
        }
    
    def get_crop_coefficient(self, crop_type, growth_stage):
        """
        Bitki katsayısı al - FAO 2023 güncellemeleri dahil ve Türkiye'ye özel genişletilmiş bitki desteği
        
        Args:
            crop_type (str): Bitki türü
            growth_stage (str): Büyüme evresi
            
        Returns:
            float: Kc katsayısı
        """
        # Önce IrrigationModel'den güncel katsayıları al
        from models.irrigation_model import IrrigationModel
        irrigation_model = IrrigationModel()
        updated_coefficients = irrigation_model.get_updated_kc_coefficients()
        
        # Bitki adını küçük harfe çevir
        crop_lower = crop_type.lower()
        
        # Doğrudan eşleşme ara
        if crop_lower in updated_coefficients:
            crop_data = updated_coefficients[crop_lower]
            if growth_stage in crop_data:
                return crop_data[growth_stage]
        
        # Türkçe bitki isimleri için özel eşleştirmeler
        crop_mappings = {
            'buğday': 'wheat',
            'mısır': 'corn', 
            'domates': 'tomato',
            'patates': 'potato',
            'pirinç': 'rice',
            'pamuk': 'cotton',
            'ayçiçeği': 'sunflower',
            'zeytin': 'olive',
            'üzüm': 'grape',
            'elma': 'apple',
            'portakal': 'orange',
            'limon': 'lemon',
            'arpa': 'barley',
            'çavdar': 'rye',
            'yulaf': 'oats',
            'darı': 'millet',
            'karabuğday': 'buckwheat',
            'biber': 'pepper',
            'patlıcan': 'eggplant',
            'salatalık': 'cucumber',
            'kabak': 'squash',
            'soğan': 'onion',
            'sarımsak': 'garlic',
            'lahana': 'cabbage',
            'karnabahar': 'cauliflower',
            'brokoli': 'broccoli',
            'marul': 'lettuce',
            'ıspanak': 'spinach',
            'roka': 'arugula',
            'maydanoz': 'parsley',
            'dereotu': 'dill',
            'kereviz': 'celery',
            'havuç': 'carrot',
            'pancar': 'beetroot',
            'turp': 'radish',
            'fasulye': 'bean',
            'bezelye': 'pea',
            'nohut': 'chickpea',
            'mercimek': 'lentil',
            'börülce': 'cowpea',
            'bakla': 'fava_bean',
            'soya': 'soybean',
            'çiğ': 'safflower',
            'kolza': 'canola',
            'aspir': 'safflower',
            'şekerpancarı': 'sugar_beet',
            'tütün': 'tobacco',
            'çay': 'tea',
            'kavun': 'melon',
            'karpuz': 'watermelon',
            'çilek': 'strawberry',
            'ahududu': 'raspberry',
            'böğürtlen': 'blackberry',
            'erik': 'plum',
            'kayısı': 'apricot',
            'kiraz': 'cherry',
            'vişne': 'sour_cherry',
            'şeftali': 'peach',
            'nektarin': 'nectarine',
            'armut': 'pear',
            'ayva': 'quince',
            'nar': 'pomegranate',
            'incir': 'fig',
            'hurma': 'persimmon',
            'kestane': 'chestnut',
            'ceviz': 'walnut',
            'badem': 'almond',
            'fındık': 'hazelnut',
            'antepfıstığı': 'pistachio',
            'mandalin': 'mandarin',
            'greyfurt': 'grapefruit',
            'bergamot': 'bergamot',
            'yonca': 'alfalfa',
            'fiğ': 'vetch',
            'korunga': 'sainfoin',
            'sorgum': 'sorghum',
            'sudan_otu': 'sudan_grass',
            'lavanta': 'lavender',
            'adaçayı': 'sage',
            'kekik': 'thyme',
            'biberiye': 'rosemary',
            'nane': 'mint',
            'melisa': 'lemon_balm',
            'kişniş': 'coriander',
            'anason': 'anise',
            'kimyon': 'cumin',
            'rezene': 'fennel'
        }
        
        # Türkçe eşleştirme kontrolü
        if crop_lower in crop_mappings:
            mapped_crop = crop_mappings[crop_lower]
            if mapped_crop in updated_coefficients:
                crop_data = updated_coefficients[mapped_crop]
                if growth_stage in crop_data:
                    return crop_data[growth_stage]
        
        # Anahtar kelime eşleşmesi (daha geniş arama)
        for key in updated_coefficients.keys():
            if crop_lower in key or key in crop_lower:
                crop_data = updated_coefficients[key]
                if growth_stage in crop_data:
                    return crop_data[growth_stage]
            
        # Kısmi eşleşme arama
        for key in updated_coefficients.keys():
            # Kelime bazında arama
            crop_words = crop_lower.split()
            key_words = key.split()
            
            for crop_word in crop_words:
                for key_word in key_words:
                    if len(crop_word) > 3 and crop_word in key_word:
                        crop_data = updated_coefficients[key]
                        if growth_stage in crop_data:
                            return crop_data[growth_stage]
                    if len(key_word) > 3 and key_word in crop_word:
                        crop_data = updated_coefficients[key]
                        if growth_stage in crop_data:
                            return crop_data[growth_stage]
        
        # Fallback olarak config'deki değerleri kullan
        if crop_type in self.crops:
            crop_data = self.crops[crop_type]
            return crop_data.get(growth_stage, crop_data.get('mid_season', 1.0))
        
        # En son fallback
        print(f"Uyarı: '{crop_type}' için Kc katsayısı bulunamadı, varsayılan değer kullanılıyor.")
        return 1.0
        """
        Belirtilen bitki ve büyüme dönemi için Kc katsayısını al
        
        Args:
            crop_type (str): Bitki türü
            growth_stage (str): Büyüme dönemi
            
        Returns:
            float: Kc katsayısı
        """
        if crop_type not in self.crops:
            return 1.0  # Varsayılan değer
        
        return self.crops[crop_type].get(growth_stage, 1.0)
    
    def get_crop_info(self, crop_type):
        """
        Bitki bilgilerini al
        """
        return self.crop_info.get(crop_type, {})
    
    def get_available_crops(self):
        """
        Mevcut bitki türlerini al
        """
        return list(self.crops.keys())
    
    def get_growth_stages(self):
        """
        Büyüme dönemlerini al
        """
        return ['initial', 'development', 'mid_season', 'late_season']
    
    def calculate_growth_stage_by_days(self, crop_type, days_after_planting):
        """
        Ekim sonrası geçen güne göre büyüme dönemini hesapla
        
        Args:
            crop_type (str): Bitki türü
            days_after_planting (int): Ekim sonrası geçen gün
            
        Returns:
            str: Büyüme dönemi
        """
        if crop_type not in self.growth_periods:
            return 'mid_season'  # Varsayılan
        
        periods = self.growth_periods[crop_type]
        
        cumulative_days = 0
        for stage, duration in periods.items():
            cumulative_days += duration
            if days_after_planting <= cumulative_days:
                return stage
        
        return 'late_season'  # Eğer tüm dönemler geçildiyse
    
    def get_optimal_conditions(self, crop_type):
        """
        Optimal yetiştirme koşullarını al
        """
        info = self.get_crop_info(crop_type)
        
        return {
            'temperature': info.get('optimal_temp', 20),
            'soil_moisture': info.get('optimal_moisture', 70),
            'min_temperature': info.get('min_temp', 5),
            'max_temperature': info.get('max_temp', 35)
        }
    
    def validate_conditions(self, crop_type, temperature, soil_moisture):
        """
        Mevcut koşulları optimal koşullarla karşılaştır
        
        Returns:
            dict: Doğrulama sonuçları ve uyarılar
        """
        optimal = self.get_optimal_conditions(crop_type)
        warnings = []
        
        if temperature < optimal['min_temperature']:
            warnings.append(f"⚠️ Sıcaklık çok düşük ({temperature}°C < {optimal['min_temperature']}°C)")
        elif temperature > optimal['max_temperature']:
            warnings.append(f"⚠️ Sıcaklık çok yüksek ({temperature}°C > {optimal['max_temperature']}°C)")
        
        if soil_moisture < optimal['soil_moisture'] - 20:
            warnings.append(f"⚠️ Toprak nemi çok düşük ({soil_moisture}% < {optimal['soil_moisture']-20}%)")
        elif soil_moisture > optimal['soil_moisture'] + 15:
            warnings.append(f"⚠️ Toprak nemi çok yüksek ({soil_moisture}% > {optimal['soil_moisture']+15}%)")
        
        return {
            'is_optimal': len(warnings) == 0,
            'warnings': warnings,
            'temperature_status': self._get_status(temperature, optimal['min_temperature'], 
                                                 optimal['temperature'], optimal['max_temperature']),
            'moisture_status': self._get_status(soil_moisture, optimal['soil_moisture']-20, 
                                              optimal['soil_moisture'], optimal['soil_moisture']+15)
        }
    
    def _get_status(self, value, min_val, optimal_val, max_val):
        """
        Değer durumunu belirle
        """
        if value < min_val or value > max_val:
            return 'critical'
        elif abs(value - optimal_val) <= optimal_val * 0.1:
            return 'optimal'
        else:
            return 'acceptable'
