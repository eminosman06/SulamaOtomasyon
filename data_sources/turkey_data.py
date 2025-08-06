"""
Türkiye'nin 81 ili ve toprak tiplerinin detaylı veritabanı
DSI Sulama AI - Türkiye özelleştirilmiş veri kaynağı
"""

class TurkeyData:
    """
    Türkiye'nin şehir koordinatları, iklim verileri ve toprak tiplerinin kapsamlı veritabanı
    """
    
    @staticmethod
    def get_city_coordinates():
        """
        Türkiye'nin 81 ilinin koordinatları ve temel bilgileri
        
        Returns:
            dict: Şehir bilgileri (koordinat, iklim bölgesi, rakım)
        """
        return {
            # A
            'adana': {
                'latitude': 37.0000, 'longitude': 35.3213,
                'climate_zone': 'akdeniz', 'elevation': 23,
                'avg_temp': 19.5, 'avg_rainfall': 677
            },
            'adiyaman': {
                'latitude': 37.7648, 'longitude': 38.2786,
                'climate_zone': 'karasal', 'elevation': 672,
                'avg_temp': 16.8, 'avg_rainfall': 584
            },
            'afyonkarahisar': {
                'latitude': 38.7507, 'longitude': 30.5567,
                'climate_zone': 'karasal', 'elevation': 1034,
                'avg_temp': 11.6, 'avg_rainfall': 432
            },
            'agri': {
                'latitude': 39.7191, 'longitude': 43.0503,
                'climate_zone': 'karasal', 'elevation': 1632,
                'avg_temp': 8.4, 'avg_rainfall': 490
            },
            'amasya': {
                'latitude': 40.6499, 'longitude': 35.8353,
                'climate_zone': 'karadeniz', 'elevation': 413,
                'avg_temp': 13.8, 'avg_rainfall': 459
            },
            'ankara': {
                'latitude': 39.9334, 'longitude': 32.8597,
                'climate_zone': 'karasal', 'elevation': 938,
                'avg_temp': 12.0, 'avg_rainfall': 415
            },
            'antalya': {
                'latitude': 36.8969, 'longitude': 30.7133,
                'climate_zone': 'akdeniz', 'elevation': 54,
                'avg_temp': 18.6, 'avg_rainfall': 1112
            },
            'artvin': {
                'latitude': 41.1828, 'longitude': 41.8183,
                'climate_zone': 'karadeniz', 'elevation': 628,
                'avg_temp': 13.1, 'avg_rainfall': 835
            },
            'aydin': {
                'latitude': 37.8560, 'longitude': 27.8416,
                'climate_zone': 'ege', 'elevation': 56,
                'avg_temp': 17.9, 'avg_rainfall': 656
            },
            
            # B
            'balikesir': {
                'latitude': 39.6484, 'longitude': 27.8826,
                'climate_zone': 'ege', 'elevation': 150,
                'avg_temp': 14.4, 'avg_rainfall': 605
            },
            'bilecik': {
                'latitude': 40.1553, 'longitude': 29.9833,
                'climate_zone': 'karasal', 'elevation': 539,
                'avg_temp': 12.5, 'avg_rainfall': 485
            },
            'bingol': {
                'latitude': 38.8854, 'longitude': 40.4924,
                'climate_zone': 'karasal', 'elevation': 1177,
                'avg_temp': 10.2, 'avg_rainfall': 967
            },
            'bitlis': {
                'latitude': 38.3938, 'longitude': 42.1232,
                'climate_zone': 'karasal', 'elevation': 1545,
                'avg_temp': 9.3, 'avg_rainfall': 1018
            },
            'bolu': {
                'latitude': 40.7348, 'longitude': 31.6061,
                'climate_zone': 'karadeniz', 'elevation': 743,
                'avg_temp': 10.9, 'avg_rainfall': 544
            },
            'burdur': {
                'latitude': 37.7204, 'longitude': 30.2900,
                'climate_zone': 'akdeniz', 'elevation': 966,
                'avg_temp': 13.4, 'avg_rainfall': 485
            },
            'bursa': {
                'latitude': 40.1885, 'longitude': 29.0610,
                'climate_zone': 'marmara', 'elevation': 155,
                'avg_temp': 14.5, 'avg_rainfall': 700
            },
            
            # C
            'canakkale': {
                'latitude': 40.1553, 'longitude': 26.4142,
                'climate_zone': 'marmara', 'elevation': 6,
                'avg_temp': 15.2, 'avg_rainfall': 605
            },
            'cankiri': {
                'latitude': 40.6013, 'longitude': 33.6134,
                'climate_zone': 'karasal', 'elevation': 751,
                'avg_temp': 10.5, 'avg_rainfall': 419
            },
            'corum': {
                'latitude': 40.5506, 'longitude': 34.9556,
                'climate_zone': 'karasal', 'elevation': 776,
                'avg_temp': 10.7, 'avg_rainfall': 456
            },
            
            # D
            'denizli': {
                'latitude': 37.7765, 'longitude': 29.0864,
                'climate_zone': 'ege', 'elevation': 425,
                'avg_temp': 16.2, 'avg_rainfall': 571
            },
            'diyarbakir': {
                'latitude': 37.9144, 'longitude': 40.2306,
                'climate_zone': 'karasal', 'elevation': 674,
                'avg_temp': 16.5, 'avg_rainfall': 482
            },
            'duzce': {
                'latitude': 40.8438, 'longitude': 31.1565,
                'climate_zone': 'karadeniz', 'elevation': 146,
                'avg_temp': 13.1, 'avg_rainfall': 829
            },
            
            # E
            'edirne': {
                'latitude': 41.6818, 'longitude': 26.5623,
                'climate_zone': 'marmara', 'elevation': 51,
                'avg_temp': 13.8, 'avg_rainfall': 580
            },
            'elazig': {
                'latitude': 38.6810, 'longitude': 39.2264,
                'climate_zone': 'karasal', 'elevation': 1067,
                'avg_temp': 13.1, 'avg_rainfall': 442
            },
            'erzincan': {
                'latitude': 39.7500, 'longitude': 39.5000,
                'climate_zone': 'karasal', 'elevation': 1185,
                'avg_temp': 11.2, 'avg_rainfall': 447
            },
            'erzurum': {
                'latitude': 39.9334, 'longitude': 41.2678,
                'climate_zone': 'karasal', 'elevation': 1853,
                'avg_temp': 5.7, 'avg_rainfall': 413
            },
            'eskisehir': {
                'latitude': 39.7667, 'longitude': 30.5256,
                'climate_zone': 'karasal', 'elevation': 792,
                'avg_temp': 11.1, 'avg_rainfall': 383
            },
            
            # G
            'gaziantep': {
                'latitude': 37.0662, 'longitude': 37.3833,
                'climate_zone': 'karasal', 'elevation': 855,
                'avg_temp': 15.4, 'avg_rainfall': 593
            },
            'giresun': {
                'latitude': 40.9128, 'longitude': 38.3895,
                'climate_zone': 'karadeniz', 'elevation': 38,
                'avg_temp': 14.1, 'avg_rainfall': 1354
            },
            'gumushane': {
                'latitude': 40.4386, 'longitude': 39.5086,
                'climate_zone': 'karadeniz', 'elevation': 1213,
                'avg_temp': 8.8, 'avg_rainfall': 453
            },
            
            # H
            'hakkari': {
                'latitude': 37.5833, 'longitude': 43.7333,
                'climate_zone': 'karasal', 'elevation': 1720,
                'avg_temp': 11.4, 'avg_rainfall': 687
            },
            'hatay': {
                'latitude': 36.4018, 'longitude': 36.3498,
                'climate_zone': 'akdeniz', 'elevation': 100,
                'avg_temp': 18.3, 'avg_rainfall': 1096
            },
            
            # I
            'igdir': {
                'latitude': 39.8880, 'longitude': 44.0048,
                'climate_zone': 'karasal', 'elevation': 853,
                'avg_temp': 11.9, 'avg_rainfall': 274
            },
            'isparta': {
                'latitude': 37.7648, 'longitude': 30.5566,
                'climate_zone': 'akdeniz', 'elevation': 997,
                'avg_temp': 12.8, 'avg_rainfall': 524
            },
            'istanbul': {
                'latitude': 41.0082, 'longitude': 28.9784,
                'climate_zone': 'marmara', 'elevation': 33,
                'avg_temp': 14.6, 'avg_rainfall': 816
            },
            'izmir': {
                'latitude': 38.4237, 'longitude': 27.1428,
                'climate_zone': 'ege', 'elevation': 25,
                'avg_temp': 17.9, 'avg_rainfall': 712
            },
            
            # K
            'kahramanmaras': {
                'latitude': 37.5858, 'longitude': 36.9371,
                'climate_zone': 'akdeniz', 'elevation': 568,
                'avg_temp': 16.5, 'avg_rainfall': 738
            },
            'karabuk': {
                'latitude': 41.2061, 'longitude': 32.6204,
                'climate_zone': 'karadeniz', 'elevation': 485,
                'avg_temp': 12.3, 'avg_rainfall': 478
            },
            'karaman': {
                'latitude': 37.1759, 'longitude': 33.2287,
                'climate_zone': 'karasal', 'elevation': 1033,
                'avg_temp': 12.6, 'avg_rainfall': 314
            },
            'kars': {
                'latitude': 40.6086, 'longitude': 43.0947,
                'climate_zone': 'karasal', 'elevation': 1768,
                'avg_temp': 4.6, 'avg_rainfall': 524
            },
            'kastamonu': {
                'latitude': 41.3887, 'longitude': 33.7827,
                'climate_zone': 'karadeniz', 'elevation': 775,
                'avg_temp': 9.8, 'avg_rainfall': 558
            },
            'kayseri': {
                'latitude': 38.7312, 'longitude': 35.4787,
                'climate_zone': 'karasal', 'elevation': 1054,
                'avg_temp': 10.2, 'avg_rainfall': 399
            },
            'kilis': {
                'latitude': 36.7184, 'longitude': 37.1212,
                'climate_zone': 'akdeniz', 'elevation': 638,
                'avg_temp': 16.1, 'avg_rainfall': 687
            },
            'kirikkale': {
                'latitude': 39.8468, 'longitude': 33.5153,
                'climate_zone': 'karasal', 'elevation': 750,
                'avg_temp': 11.6, 'avg_rainfall': 415
            },
            'kirklareli': {
                'latitude': 41.7333, 'longitude': 27.2167,
                'climate_zone': 'marmara', 'elevation': 232,
                'avg_temp': 12.9, 'avg_rainfall': 588
            },
            'kirsehir': {
                'latitude': 39.1425, 'longitude': 34.1709,
                'climate_zone': 'karasal', 'elevation': 1007,
                'avg_temp': 11.4, 'avg_rainfall': 385
            },
            'kocaeli': {
                'latitude': 40.8533, 'longitude': 29.8815,
                'climate_zone': 'marmara', 'elevation': 74,
                'avg_temp': 14.1, 'avg_rainfall': 1061
            },
            'konya': {
                'latitude': 37.8667, 'longitude': 32.4833,
                'climate_zone': 'karasal', 'elevation': 1016,
                'avg_temp': 11.5, 'avg_rainfall': 323
            },
            'kutahya': {
                'latitude': 39.4167, 'longitude': 29.9833,
                'climate_zone': 'karasal', 'elevation': 969,
                'avg_temp': 11.3, 'avg_rainfall': 510
            },
            
            # M
            'malatya': {
                'latitude': 38.3552, 'longitude': 38.3095,
                'climate_zone': 'karasal', 'elevation': 954,
                'avg_temp': 13.6, 'avg_rainfall': 412
            },
            'manisa': {
                'latitude': 38.6191, 'longitude': 27.4289,
                'climate_zone': 'ege', 'elevation': 71,
                'avg_temp': 16.7, 'avg_rainfall': 720
            },
            'mardin': {
                'latitude': 37.3212, 'longitude': 40.7245,
                'climate_zone': 'karasal', 'elevation': 1083,
                'avg_temp': 16.8, 'avg_rainfall': 641
            },
            'mersin': {
                'latitude': 36.8000, 'longitude': 34.6333,
                'climate_zone': 'akdeniz', 'elevation': 10,
                'avg_temp': 19.1, 'avg_rainfall': 553
            },
            'mugla': {
                'latitude': 37.2153, 'longitude': 28.3636,
                'climate_zone': 'ege', 'elevation': 646,
                'avg_temp': 15.9, 'avg_rainfall': 1232
            },
            'mus': {
                'latitude': 38.9462, 'longitude': 41.7539,
                'climate_zone': 'karasal', 'elevation': 1322,
                'avg_temp': 9.7, 'avg_rainfall': 1365
            },
            
            # N
            'nevsehir': {
                'latitude': 38.6939, 'longitude': 34.6857,
                'climate_zone': 'karasal', 'elevation': 1260,
                'avg_temp': 10.0, 'avg_rainfall': 415
            },
            'nigde': {
                'latitude': 37.9667, 'longitude': 34.6833,
                'climate_zone': 'karasal', 'elevation': 1229,
                'avg_temp': 10.8, 'avg_rainfall': 337
            },
            
            # O
            'ordu': {
                'latitude': 40.9839, 'longitude': 37.8764,
                'climate_zone': 'karadeniz', 'elevation': 4,
                'avg_temp': 14.2, 'avg_rainfall': 1041
            },
            'osmaniye': {
                'latitude': 37.0742, 'longitude': 36.2461,
                'climate_zone': 'akdeniz', 'elevation': 125,
                'avg_temp': 18.5, 'avg_rainfall': 734
            },
            
            # R
            'rize': {
                'latitude': 41.0201, 'longitude': 40.5234,
                'climate_zone': 'karadeniz', 'elevation': 3,
                'avg_temp': 13.9, 'avg_rainfall': 2438
            },
            
            # S
            'sakarya': {
                'latitude': 40.6940, 'longitude': 30.4358,
                'climate_zone': 'marmara', 'elevation': 31,
                'avg_temp': 14.1, 'avg_rainfall': 1042
            },
            'samsun': {
                'latitude': 41.2928, 'longitude': 36.3313,
                'climate_zone': 'karadeniz', 'elevation': 4,
                'avg_temp': 14.6, 'avg_rainfall': 741
            },
            'sanliurfa': {
                'latitude': 37.1591, 'longitude': 38.7969,
                'climate_zone': 'karasal', 'elevation': 518,
                'avg_temp': 18.8, 'avg_rainfall': 453
            },
            'siirt': {
                'latitude': 37.9273, 'longitude': 41.9171,
                'climate_zone': 'karasal', 'elevation': 896,
                'avg_temp': 15.0, 'avg_rainfall': 704
            },
            'sinop': {
                'latitude': 42.0231, 'longitude': 35.1531,
                'climate_zone': 'karadeniz', 'elevation': 32,
                'avg_temp': 13.8, 'avg_rainfall': 704
            },
            'sirnak': {
                'latitude': 37.4187, 'longitude': 42.4918,
                'climate_zone': 'karasal', 'elevation': 1350,
                'avg_temp': 15.1, 'avg_rainfall': 685
            },
            'sivas': {
                'latitude': 39.7477, 'longitude': 37.0179,
                'climate_zone': 'karasal', 'elevation': 1285,
                'avg_temp': 9.2, 'avg_rainfall': 432
            },
            
            # T
            'tekirdag': {
                'latitude': 40.9833, 'longitude': 27.5167,
                'climate_zone': 'marmara', 'elevation': 138,
                'avg_temp': 13.9, 'avg_rainfall': 598
            },
            'tokat': {
                'latitude': 40.3167, 'longitude': 36.5500,
                'climate_zone': 'karasal', 'elevation': 623,
                'avg_temp': 12.0, 'avg_rainfall': 444
            },
            'trabzon': {
                'latitude': 41.0015, 'longitude': 39.7178,
                'climate_zone': 'karadeniz', 'elevation': 106,
                'avg_temp': 14.7, 'avg_rainfall': 823
            },
            'tunceli': {
                'latitude': 39.1079, 'longitude': 39.5401,
                'climate_zone': 'karasal', 'elevation': 930,
                'avg_temp': 12.9, 'avg_rainfall': 896
            },
            
            # U
            'usak': {
                'latitude': 38.6823, 'longitude': 29.4082,
                'climate_zone': 'ege', 'elevation': 919,
                'avg_temp': 12.0, 'avg_rainfall': 580
            },
            
            # V
            'van': {
                'latitude': 38.4891, 'longitude': 43.4089,
                'climate_zone': 'karasal', 'elevation': 1727,
                'avg_temp': 9.7, 'avg_rainfall': 417
            },
            
            # Y
            'yalova': {
                'latitude': 40.6500, 'longitude': 29.2667,
                'climate_zone': 'marmara', 'elevation': 4,
                'avg_temp': 14.5, 'avg_rainfall': 744
            },
            'yozgat': {
                'latitude': 39.8181, 'longitude': 34.8147,
                'climate_zone': 'karasal', 'elevation': 1298,
                'avg_temp': 9.4, 'avg_rainfall': 418
            },
            
            # Z
            'zonguldak': {
                'latitude': 41.4564, 'longitude': 31.7987,
                'climate_zone': 'karadeniz', 'elevation': 135,
                'avg_temp': 13.0, 'avg_rainfall': 1227
            },
            
            # Eksik iller (68-81 plaka kodları)
            'aksaray': {
                'latitude': 38.3687, 'longitude': 34.0370,
                'climate_zone': 'karasal', 'elevation': 965,
                'avg_temp': 11.7, 'avg_rainfall': 371
            },
            'bayburt': {
                'latitude': 40.2552, 'longitude': 40.2249,
                'climate_zone': 'karasal', 'elevation': 1584,
                'avg_temp': 7.9, 'avg_rainfall': 541
            },
            'batman': {
                'latitude': 37.8812, 'longitude': 41.1351,
                'climate_zone': 'karasal', 'elevation': 540,
                'avg_temp': 16.5, 'avg_rainfall': 584
            },
            'bartin': {
                'latitude': 41.6344, 'longitude': 32.3375,
                'climate_zone': 'karadeniz', 'elevation': 325,
                'avg_temp': 12.8, 'avg_rainfall': 1050
            },
            'ardahan': {
                'latitude': 41.1105, 'longitude': 42.7022,
                'climate_zone': 'karasal', 'elevation': 1829,
                'avg_temp': 5.8, 'avg_rainfall': 515
            }
        }
    
    @staticmethod
    def get_soil_properties(soil_type=None):
        """
        Türkiye'deki toprak tiplerinin su tutma ve sulama özellikleri
        
        Args:
            soil_type (str, optional): Belirli bir toprak tipi istenirse
        
        Returns:
            dict: Toprak tipi özellikleri (tüm topraklar veya belirli toprak)
        """
        all_soil_properties = {
            # Ana toprak grupları
            'tınlı': {
                'name_tr': 'Tınlı Toprak',
                'water_holding_capacity': 0.25,  # 25% hacimsel
                'infiltration_rate': 15,  # mm/saat
                'field_capacity': 0.22,
                'wilting_point': 0.10,
                'bulk_density': 1.3,  # g/cm³
                'organic_matter': 3.0,  # %
                'ph_range': [6.5, 7.5],
                'irrigation_efficiency': 0.85,
                'description': 'İdeal tarım toprağı - kum, kil ve silt dengesi'
            },
            'killi': {
                'name_tr': 'Killi Toprak',
                'water_holding_capacity': 0.35,
                'infiltration_rate': 3,
                'field_capacity': 0.32,
                'wilting_point': 0.18,
                'bulk_density': 1.1,
                'organic_matter': 4.0,
                'ph_range': [6.0, 8.0],
                'irrigation_efficiency': 0.75,
                'description': 'Ağır toprak - yüksek su tutma, yavaş drenaj'
            },
            'kumlu': {
                'name_tr': 'Kumlu Toprak',
                'water_holding_capacity': 0.12,
                'infiltration_rate': 30,
                'field_capacity': 0.10,
                'wilting_point': 0.04,
                'bulk_density': 1.6,
                'organic_matter': 1.5,
                'ph_range': [5.5, 7.0],
                'irrigation_efficiency': 0.65,
                'description': 'Hafif toprak - hızlı drenaj, sık sulama gerekir'
            },
            'siltli': {
                'name_tr': 'Siltli Toprak',
                'water_holding_capacity': 0.28,
                'infiltration_rate': 8,
                'field_capacity': 0.25,
                'wilting_point': 0.12,
                'bulk_density': 1.25,
                'organic_matter': 2.5,
                'ph_range': [6.0, 7.5],
                'irrigation_efficiency': 0.80,
                'description': 'Orta ağır toprak - iyi su tutma'
            },
            
            # Türkiye'nin özel toprak tipleri
            'alluviyal': {
                'name_tr': 'Alüvyal Topraklar',
                'water_holding_capacity': 0.30,
                'infiltration_rate': 12,
                'field_capacity': 0.28,
                'wilting_point': 0.14,
                'bulk_density': 1.2,
                'organic_matter': 3.5,
                'ph_range': [6.5, 8.0],
                'irrigation_efficiency': 0.88,
                'description': 'Akarsu ağızları - çok verimli, organik madde zengin'
            },
            'cernozem': {
                'name_tr': 'Çernozem (Karaağaç)',
                'water_holding_capacity': 0.32,
                'infiltration_rate': 10,
                'field_capacity': 0.30,
                'wilting_point': 0.16,
                'bulk_density': 1.15,
                'organic_matter': 5.0,
                'ph_range': [6.8, 7.8],
                'irrigation_efficiency': 0.90,
                'description': 'Karadeniz bölgesi - çok verimli, organik madde çok yüksek'
            },
            'kestane': {
                'name_tr': 'Kestane Rengi Topraklar',
                'water_holding_capacity': 0.20,
                'infiltration_rate': 8,
                'field_capacity': 0.18,
                'wilting_point': 0.08,
                'bulk_density': 1.35,
                'organic_matter': 2.0,
                'ph_range': [7.0, 8.5],
                'irrigation_efficiency': 0.75,
                'description': 'İç Anadolu - orta verimli, kireç birikimi'
            },
            'akdeniz_kirmiisi': {
                'name_tr': 'Akdeniz Kırmızısı',
                'water_holding_capacity': 0.25,
                'infiltration_rate': 12,
                'field_capacity': 0.23,
                'wilting_point': 0.12,
                'bulk_density': 1.25,
                'organic_matter': 2.8,
                'ph_range': [6.5, 7.5],
                'irrigation_efficiency': 0.82,
                'description': 'Akdeniz sahili - iyi drenaj, narenciye için ideal'
            },
            'kahverengi_orman': {
                'name_tr': 'Kahverengi Orman Toprakları',
                'water_holding_capacity': 0.28,
                'infiltration_rate': 15,
                'field_capacity': 0.26,
                'wilting_point': 0.13,
                'bulk_density': 1.2,
                'organic_matter': 4.2,
                'ph_range': [5.5, 6.5],
                'irrigation_efficiency': 0.85,
                'description': 'Orman altı - asitli, organik madde yüksek'
            },
            'kolluval': {
                'name_tr': 'Kolüvyal Topraklar',
                'water_holding_capacity': 0.22,
                'infiltration_rate': 18,
                'field_capacity': 0.20,
                'wilting_point': 0.09,
                'bulk_density': 1.4,
                'organic_matter': 2.2,
                'ph_range': [6.0, 7.8],
                'irrigation_efficiency': 0.78,
                'description': 'Yamaç etek - gevşek yapı, iyi drenaj'
            },
            'hidromorf': {
                'name_tr': 'Hidromorf Topraklar',
                'water_holding_capacity': 0.45,
                'infiltration_rate': 2,
                'field_capacity': 0.42,
                'wilting_point': 0.25,
                'bulk_density': 0.9,
                'organic_matter': 6.0,
                'ph_range': [5.0, 7.0],
                'irrigation_efficiency': 0.60,
                'description': 'Sulak alan - çok yüksek nem, drenaj problemi'
            },
            'regosol': {
                'name_tr': 'Regosol (Genç Toprak)',
                'water_holding_capacity': 0.15,
                'infiltration_rate': 25,
                'field_capacity': 0.13,
                'wilting_point': 0.06,
                'bulk_density': 1.5,
                'organic_matter': 1.0,
                'ph_range': [6.0, 8.0],
                'irrigation_efficiency': 0.70,
                'description': 'Genç toprak - az gelişmiş, sık sulama gerekir'
            },
            'rendzina': {
                'name_tr': 'Rendzina',
                'water_holding_capacity': 0.18,
                'infiltration_rate': 20,
                'field_capacity': 0.16,
                'wilting_point': 0.07,
                'bulk_density': 1.4,
                'organic_matter': 3.0,
                'ph_range': [7.5, 8.5],
                'irrigation_efficiency': 0.75,
                'description': 'Kireçli ana materyal - alkalin, iyi drenaj'
            },
            'solonetz': {
                'name_tr': 'Solonetz (Tuzlu-Alkali)',
                'water_holding_capacity': 0.20,
                'infiltration_rate': 5,
                'field_capacity': 0.18,
                'wilting_point': 0.12,
                'bulk_density': 1.45,
                'organic_matter': 1.5,
                'ph_range': [8.5, 10.0],
                'irrigation_efficiency': 0.50,
                'description': 'Tuzlu-alkalin - özel yönetim gerekir'
            },
            'soloncak': {
                'name_tr': 'Solonçak (Tuzlu)',
                'water_holding_capacity': 0.15,
                'infiltration_rate': 3,
                'field_capacity': 0.13,
                'wilting_point': 0.10,
                'bulk_density': 1.5,
                'organic_matter': 1.0,
                'ph_range': [7.5, 9.0],
                'irrigation_efficiency': 0.45,
                'description': 'Tuzlu toprak - tuzdan arındırma gerekir'
            },
            'vertisol': {
                'name_tr': 'Vertisol (Şişme-Büzülme)',
                'water_holding_capacity': 0.40,
                'infiltration_rate': 1,
                'field_capacity': 0.38,
                'wilting_point': 0.22,
                'bulk_density': 1.0,
                'organic_matter': 2.5,
                'ph_range': [6.5, 8.0],
                'irrigation_efficiency': 0.65,
                'description': 'Şişen kil - özel sulama tekniği gerekir'
            },
            'organik': {
                'name_tr': 'Organik Topraklar (Turba)',
                'water_holding_capacity': 0.65,
                'infiltration_rate': 5,
                'field_capacity': 0.60,
                'wilting_point': 0.30,
                'bulk_density': 0.5,
                'organic_matter': 25.0,
                'ph_range': [4.0, 6.0],
                'irrigation_efficiency': 0.85,
                'description': 'Turba - çok yüksek organik madde, asitli'
            },
            'volkanik': {
                'name_tr': 'Volkanik Topraklar (Andosol)',
                'water_holding_capacity': 0.50,
                'infiltration_rate': 20,
                'field_capacity': 0.45,
                'wilting_point': 0.20,
                'bulk_density': 0.8,
                'organic_matter': 8.0,
                'ph_range': [5.5, 6.5],
                'irrigation_efficiency': 0.90,
                'description': 'Volkanik - çok verimli, yüksek su tutma'
            },
            'kirecsiz_kahverengi': {
                'name_tr': 'Kireçsiz Kahverengi',
                'water_holding_capacity': 0.24,
                'infiltration_rate': 12,
                'field_capacity': 0.22,
                'wilting_point': 0.11,
                'bulk_density': 1.3,
                'organic_matter': 2.5,
                'ph_range': [6.0, 7.0],
                'irrigation_efficiency': 0.80,
                'description': 'Asitli kahverengi - orta verimli'
            },
            'kirec_topraklari': {
                'name_tr': 'Kireç Toprakları',
                'water_holding_capacity': 0.16,
                'infiltration_rate': 25,
                'field_capacity': 0.14,
                'wilting_point': 0.06,
                'bulk_density': 1.45,
                'organic_matter': 1.8,
                'ph_range': [7.8, 8.8],
                'irrigation_efficiency': 0.72,
                'description': 'Kireç zengin - alkalin, hızlı drenaj'
            },
            'step': {
                'name_tr': 'Step Toprakları',
                'water_holding_capacity': 0.18,
                'infiltration_rate': 8,
                'field_capacity': 0.16,
                'wilting_point': 0.08,
                'bulk_density': 1.4,
                'organic_matter': 1.5,
                'ph_range': [7.0, 8.5],
                'irrigation_efficiency': 0.70,
                'description': 'Kurak iklim - az organik madde'
            },
            'yuksek_dag': {
                'name_tr': 'Yüksek Dağ Toprakları',
                'water_holding_capacity': 0.20,
                'infiltration_rate': 15,
                'field_capacity': 0.18,
                'wilting_point': 0.08,
                'bulk_density': 1.35,
                'organic_matter': 2.0,
                'ph_range': [5.5, 7.0],
                'irrigation_efficiency': 0.75,
                'description': 'Yüksek rakım - soğuk iklim, yavaş gelişim'
            },
            
            # Karışım topraklar - Türkiye'de yaygın bulunan karışım türleri
            'kumlu_tinli': {
                'name_tr': 'Kumlu Tınlı Toprak',
                'water_holding_capacity': 0.18,
                'infiltration_rate': 20,
                'field_capacity': 0.16,
                'wilting_point': 0.07,
                'bulk_density': 1.45,
                'organic_matter': 2.2,
                'ph_range': [6.0, 7.5],
                'irrigation_efficiency': 0.78,
                'description': 'Kum + tın karışımı - iyi drenaj, orta su tutma'
            },
            'killi_tinli': {
                'name_tr': 'Killi Tınlı Toprak',
                'water_holding_capacity': 0.30,
                'infiltration_rate': 8,
                'field_capacity': 0.28,
                'wilting_point': 0.14,
                'bulk_density': 1.25,
                'organic_matter': 3.5,
                'ph_range': [6.5, 7.8],
                'irrigation_efficiency': 0.82,
                'description': 'Kil + tın karışımı - yüksek su tutma, orta drenaj'
            },
            'siltli_tinli': {
                'name_tr': 'Siltli Tınlı Toprak',
                'water_holding_capacity': 0.26,
                'infiltration_rate': 12,
                'field_capacity': 0.24,
                'wilting_point': 0.11,
                'bulk_density': 1.28,
                'organic_matter': 2.8,
                'ph_range': [6.2, 7.6],
                'irrigation_efficiency': 0.83,
                'description': 'Silt + tın karışımı - iyi su tutma ve drenaj dengesi'
            },
            'kumlu_killi': {
                'name_tr': 'Kumlu Killi Toprak',
                'water_holding_capacity': 0.24,
                'infiltration_rate': 10,
                'field_capacity': 0.22,
                'wilting_point': 0.12,
                'bulk_density': 1.35,
                'organic_matter': 2.5,
                'ph_range': [6.0, 7.8],
                'irrigation_efficiency': 0.76,
                'description': 'Kum + kil karışımı - orta su tutma, değişken drenaj'
            },
            'siltli_killi': {
                'name_tr': 'Siltli Killi Toprak',
                'water_holding_capacity': 0.32,
                'infiltration_rate': 5,
                'field_capacity': 0.30,
                'wilting_point': 0.16,
                'bulk_density': 1.18,
                'organic_matter': 3.8,
                'ph_range': [6.5, 8.0],
                'irrigation_efficiency': 0.78,
                'description': 'Silt + kil karışımı - yüksek su tutma, yavaş drenaj'
            },
            'turba_tinli': {
                'name_tr': 'Turbali Tınlı Toprak',
                'water_holding_capacity': 0.45,
                'infiltration_rate': 8,
                'field_capacity': 0.40,
                'wilting_point': 0.18,
                'bulk_density': 0.9,
                'organic_matter': 12.0,
                'ph_range': [5.0, 6.5],
                'irrigation_efficiency': 0.88,
                'description': 'Organik + tın karışımı - çok yüksek su tutma ve verimlilik'
            }
        }
        
        # Belirli bir toprak tipi istenirse onu döndür
        if soil_type:
            return all_soil_properties.get(soil_type)
        
        # Hiçbir parametre verilmemişse tüm toprak tiplerini döndür
        return all_soil_properties
    
    @staticmethod
    def get_city_soil_types():
        """
        Şehirlere göre yaygın toprak tiplerini döndürür
        Her şehrin baskın toprak tipleri coğrafi konumuna göre
        
        Returns:
            dict: Şehir - toprak tipi eşleştirmesi
        """
        return {
            # Akdeniz Bölgesi - Kırmızı topraklar ve alüvyal
            'adana': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
            'antalya': ['akdeniz_kirmiisi', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
            'mersin': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'siltli_tinli'],
            'hatay': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'killi_tinli'],
            'isparta': ['kirecsiz_kahverengi', 'tinli', 'kestane', 'siltli_tinli'],
            'burdur': ['kirecsiz_kahverengi', 'tinli', 'kestane', 'kumlu_tinli'],
            'kahramanmaras': ['akdeniz_kirmiisi', 'tinli', 'killi_tinli', 'kestane'],
            'osmaniye': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
            
            # Karadeniz Bölgesi - Çernozem ve orman toprakları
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
            
            # İç Anadolu - Kestane rengi ve step toprakları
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
            
            # Ege Bölgesi - Akdeniz kırmızısı ve alüvyal
            'izmir': ['akdeniz_kirmiisi', 'alluviyal', 'tinli', 'kumlu_tinli'],
            'manisa': ['akdeniz_kirmiisi', 'alluviyal', 'tinli', 'siltli_tinli'],
            'aydin': ['alluviyal', 'akdeniz_kirmiisi', 'tinli', 'kumlu_tinli'],
            'denizli': ['kirecsiz_kahverengi', 'tinli', 'alluviyal', 'siltli_tinli'],
            'mugla': ['akdeniz_kirmiisi', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
            'balikesir': ['alluviyal', 'tinli', 'kestane', 'siltli_tinli'],
            'canakkale': ['alluviyal', 'tinli', 'kestane', 'kumlu_tinli'],
            'kutahya': ['kestane', 'tinli', 'kirecsiz_kahverengi', 'siltli_tinli'],
            'usak': ['kestane', 'tinli', 'kirecsiz_kahverengi', 'kumlu_tinli'],
            
            # Marmara Bölgesi - Çernozem ve alüvyal
            'istanbul': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
            'bursa': ['cernozem', 'alluviyal', 'tinli', 'siltli_tinli'],
            'kocaeli': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
            'sakarya': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
            'tekirdag': ['cernozem', 'alluviyal', 'tinli', 'killi_tinli'],
            'edirne': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
            'kirklareli': ['cernozem', 'tinli', 'killi_tinli', 'alluviyal'],
            'bilecik': ['cernozem', 'tinli', 'killi_tinli', 'kestane'],
            'yalova': ['alluviyal', 'cernozem', 'tinli', 'siltli_tinli'],
            
            # Doğu Anadolu - Yüksek dağ ve volkanik topraklar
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
            
            # Güneydoğu Anadolu - Kestane ve alüvyal
            'diyarbakir': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
            'sanliurfa': ['kestane', 'alluviyal', 'tinli', 'kirec_topraklari'],
            'gaziantep': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
            'adiyaman': ['kestane', 'alluviyal', 'tinli', 'killi_tinli'],
            'mardin': ['kestane', 'kirec_topraklari', 'tinli', 'step'],
            'batman': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
            'siirt': ['kestane', 'tinli', 'kolluval', 'killi_tinli'],
            'sirnak': ['kestane', 'kirec_topraklari', 'tinli', 'step'],
            'kilis': ['kestane', 'alluviyal', 'tinli', 'siltli_tinli'],
            
            # Özel durumlar ve sulak alanlar
            'tuz_golu_cevres': ['solonetz', 'soloncak', 'step', 'kestane'],
            'meric_deltasi': ['hidromorf', 'alluviyal', 'organik', 'turba_tinli'],
            'cukurova': ['alluviyal', 'tinli', 'siltli_tinli', 'killi_tinli']
        }
    
    @staticmethod
    def get_city_data(city_name):
        """
        Belirli bir şehir için tüm verileri getir
        
        Args:
            city_name (str): Şehir adı
            
        Returns:
            dict: Şehir koordinatları ve iklim bilgileri
        """
        cities = TurkeyData.get_city_coordinates()
        return cities.get(city_name.lower(), None)
    
    @staticmethod
    def get_soil_data(soil_type):
        """
        Belirli bir toprak tipi için özellikleri getir
        
        Args:
            soil_type (str): Toprak tipi
            
        Returns:
            dict: Toprak özellikleri
        """
        soils = TurkeyData.get_soil_properties()
        return soils.get(soil_type.lower(), None)
    
    @staticmethod
    def get_climate_zones():
        """
        Türkiye'nin iklim bölgeleri
        
        Returns:
            dict: İklim bölgesi özellikleri
        """
        return {
            'akdeniz': {
                'name_tr': 'Akdeniz İklimi',
                'characteristics': 'Yazları sıcak-kurak, kışları ılık-yağışlı',
                'avg_temp_summer': 28,
                'avg_temp_winter': 12,
                'rainfall_pattern': 'winter_dominant',
                'et0_factor': 1.2
            },
            'karadeniz': {
                'name_tr': 'Karadeniz İklimi',
                'characteristics': 'Yıl boyunca yağışlı, ılıman',
                'avg_temp_summer': 24,
                'avg_temp_winter': 8,
                'rainfall_pattern': 'uniform',
                'et0_factor': 0.9
            },
            'karasal': {
                'name_tr': 'Karasal İklim',
                'characteristics': 'Yazları sıcak-kurak, kışları soğuk-kar',
                'avg_temp_summer': 26,
                'avg_temp_winter': 2,
                'rainfall_pattern': 'spring_dominant',
                'et0_factor': 1.1
            },
            'ege': {
                'name_tr': 'Ege İklimi',
                'characteristics': 'Akdeniz geçişli, ılıman',
                'avg_temp_summer': 26,
                'avg_temp_winter': 10,
                'rainfall_pattern': 'winter_dominant',
                'et0_factor': 1.0
            },
            'marmara': {
                'name_tr': 'Marmara İklimi',
                'characteristics': 'Geçiş iklimi, ılıman',
                'avg_temp_summer': 25,
                'avg_temp_winter': 6,
                'rainfall_pattern': 'uniform',
                'et0_factor': 0.95
            }
        }
