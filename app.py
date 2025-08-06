from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime
import traceback

# Model ve utility import'ları
from models.irrigation_model import IrrigationModel
from models.crop_database import CropDatabase
from utils.weather_api import WeatherAPI
from utils.calculations import CalculationUtils
from utils.history_manager import HistoryManager
from config import Config

# Flask uygulaması
app = Flask(__name__)
app.config.from_object(Config)

# Sınıf örnekleri
irrigation_model = IrrigationModel()
crop_db = CropDatabase()
weather_api = WeatherAPI()
history_manager = HistoryManager()

@app.route('/')
def index():
    """Ana sayfa"""
    return render_template('index.html')

@app.route('/test')
def test():
    """Test endpoint"""
    return jsonify({'status': 'OK', 'message': 'API çalışıyor'})

@app.route('/compare_calculations', methods=['POST'])
def compare_calculations():
    """API vs Manuel sensör karşılaştırması"""
    try:
        print("🔄 Karşılaştırma endpoint çağrıldı")
        
        # Form verilerini al ve debug
        print("📝 Form verileri:")
        for key, value in request.form.items():
            print(f"  {key}: {value}")
        
        # Form verilerini parse et
        data = {
            'location': request.form.get('location', ''),
            'latitude': float(request.form.get('latitude', 0) or 0),
            'longitude': float(request.form.get('longitude', 0) or 0),
            'crop_type': request.form.get('crop_type', ''),
            'planting_date': request.form.get('planting_date', ''),
            'field_area': float(request.form.get('field_area', 1) or 1),
            'irrigation_system': request.form.get('irrigation_system', 'damlama'),
            'flow_rate': float(request.form.get('flow_rate', 10) or 10),  # Akış hızı eklendi
            'soil_type': request.form.get('soil_type', 'killi'),
            'irrigation_frequency': int(request.form.get('irrigation_frequency', 1) or 1),
            'soil_moisture': float(request.form.get('soil_moisture', 50) or 50),
            'temperature': float(request.form.get('temperature', 25) or 25),
            'humidity': float(request.form.get('humidity', 60) or 60),
            'light_intensity': float(request.form.get('light_intensity', 70) or 70),
            'wind_speed': float(request.form.get('wind_speed', 5) or 5)
        }
        
        print(f"🏷️ Parse edilmiş veriler: {data}")
        print(f"🌍 Konum: {data['location']} ({data['latitude']}, {data['longitude']})")
        
        # 1. API ile hesaplama (hava durumu API'si öncelikli)
        print("🌐 API ile hesaplama başlatılıyor...")
        api_result = irrigation_model.calculate_irrigation(
            crop_type=data['crop_type'],
            planting_date=data['planting_date'],
            field_area=data['field_area'],
            irrigation_system=data['irrigation_system'],
            flow_rate=data['flow_rate'],  # Akış hızı eklendi
            soil_type=data['soil_type'],
            irrigation_frequency=data['irrigation_frequency'],
            location=data['location'],
            latitude=data['latitude'],
            longitude=data['longitude'],
            manual_sensors={},  # API öncelikli - manuel sensör verisi yok
            use_manual_weather=False
        )
        print(f"✅ API sonuç: {api_result}")
        
        # 2. Manuel sensörlerle hesaplama
        print("📱 Manuel sensörlerle hesaplama başlatılıyor...")
        manual_sensors = {
            'soil_moisture': data['soil_moisture'],
            'temperature': data['temperature'],
            'humidity': data['humidity'],
            'light_intensity': data['light_intensity'],
            'wind_speed': data['wind_speed']
        }
        
        print(f"🎛️ Manuel sensör verileri:")
        for key, value in manual_sensors.items():
            print(f"  {key}: {value}")
        
        manual_result = irrigation_model.calculate_irrigation(
            crop_type=data['crop_type'],
            planting_date=data['planting_date'],
            field_area=data['field_area'],
            irrigation_system=data['irrigation_system'],
            flow_rate=data['flow_rate'],  # Akış hızı eklendi
            soil_type=data['soil_type'],
            irrigation_frequency=data['irrigation_frequency'],
            location=data['location'],
            latitude=data['latitude'],
            longitude=data['longitude'],
            manual_sensors=manual_sensors,
            use_manual_weather=True  # Manuel sensör verisi öncelikli
        )
        print(f"✅ Manuel sonuç: {manual_result}")
        
        # Hava durumu kaynak bilgilerini hazırla
        api_weather_info = f"API: {api_result.get('temperature', 'N/A')}°C, %{api_result.get('humidity', 'N/A')} nem"
        manual_weather_info = f"Manuel: {data['temperature']}°C, %{data['humidity']} nem"
        
        # Veri kalitesi bilgisi
        weather_data = weather_api.get_weather_data(data['latitude'], data['longitude'], data['location'])
        data_quality = "API verisi mevcut ve güncel" if weather_data and weather_data.get('temperature') > 0 else "API verisi mevcut değil, tahmin kullanıldı"
        
        print(f"📊 API sonuç: {api_result.get('irrigation_time', 0)} dk")
        print(f"📊 Manuel sonuç: {manual_result.get('irrigation_time', 0)} dk")
        
        comparison_result = {
            'api_results': {
                'weather_info': api_weather_info,
                'et0': round(api_result.get('et0', 0), 2),
                'etc': round(api_result.get('etc', 0), 2),
                'irrigation_need': round(api_result.get('irrigation_need', 0), 2),
                'irrigation_time': round(api_result.get('irrigation_time', 0), 1)
            },
            'manual_results': {
                'weather_info': manual_weather_info,
                'et0': round(manual_result.get('et0', 0), 2),
                'etc': round(manual_result.get('etc', 0), 2),
                'irrigation_need': round(manual_result.get('irrigation_need', 0), 2),
                'irrigation_time': round(manual_result.get('irrigation_time', 0), 1)
            },
            'data_quality_info': data_quality
        }
        
        print(f"🎯 Final sonuç: {comparison_result}")
        
        # Karşılaştırma sonucunu da geçmişe kaydet
        try:
            print("🔄 Geçmiş kaydetme başlatılıyor...")
            user_data = {
                'user_info': {
                    'name': request.form.get('user_name', 'Anonim'),
                    'field_area': data.get('field_area', 0),
                    'latitude': data.get('latitude', 0),
                    'longitude': data.get('longitude', 0)
                },
                'crop_info': {
                    'crop_type': data.get('crop_type', 'bilinmiyor'),
                    'growth_stage': request.form.get('growth_stage', 'mid_season'),
                    'planting_date': data.get('planting_date', '2024-01-01')
                },
                'irrigation_system': {
                    'type': data.get('irrigation_system', 'drip'),
                    'flow_rate': data.get('flow_rate', 10),
                    'efficiency': 85  # default
                },
                'sensor_data': {
                    'soil_moisture': data.get('soil_moisture', 50),
                    'temperature': data.get('temperature', 25),
                    'humidity': data.get('humidity', 60),
                    'light_intensity': data.get('light_intensity', 70),
                    'wind_speed': data.get('wind_speed', 5)
                }
            }
            print(f"🏷️ User data hazırlandı: {user_data}")
            
            # API sonucunu ana format olarak kullan
            history_result = {
                'weather_data': {
                    'temperature': api_result.get('temperature', 0),
                    'humidity': api_result.get('humidity', 0),
                    'wind_speed': api_result.get('wind_speed', 0),
                    'source': 'api_comparison'
                },
                'water_requirement': {
                    'daily_water_need_liters': api_result.get('water_volume', 0) * 1000,  # m³ to L
                    'water_need_m3': api_result.get('water_volume', 0),
                    'weekly_water_need_m3': api_result.get('water_volume', 0) * 7
                },
                'irrigation_schedule': {
                    'duration_hours': api_result.get('irrigation_time', 0) / 60,  # dk to saat
                    'sessions_per_day': api_result.get('sessions_per_day', 1)
                },
                'cost_analysis': {
                    'daily_cost_tl': api_result.get('daily_cost', 0),
                    'weekly_cost_tl': api_result.get('daily_cost', 0) * 7,
                    'monthly_cost_tl': api_result.get('daily_cost', 0) * 30,
                    'yearly_cost_tl': api_result.get('daily_cost', 0) * 365,
                    'unit_cost': 2.5
                },
                'recommendations': api_result.get('recommendations', []),
                'comparison_data': comparison_result  # Ek karşılaştırma verisi
            }
            print(f"🎯 History result hazırlandı: {history_result}")
            
            print("💾 HistoryManager.save_calculation çağrılıyor...")
            save_success = history_manager.save_calculation(user_data, history_result)
            print(f"✅ Save result: {save_success}")
            
            if save_success:
                app.logger.info("✅ Karşılaştırma sonucu geçmişe kaydedildi")
            else:
                app.logger.warning("⚠️ Geçmişe kaydetme başarısız oldu")
        except Exception as save_error:
            app.logger.error(f"⚠️ Karşılaştırma kaydetme hatası: {save_error}")
            # Kayıt hatası ana işlemi etkilemez
        
        return jsonify(comparison_result)
        
    except Exception as e:
        print(f"❌ Karşılaştırma hatası: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Karşılaştırma sırasında hata: {str(e)}'}), 500

@app.route('/api/calculate', methods=['POST'])
def calculate_irrigation():
    """
    Sulama ihtiyacı hesaplama API endpoint'i
    """
    try:
        data = request.get_json()
        
        # Veri doğrulama
        if not data:
            return jsonify({'error': 'Veri bulunamadı'}), 400
        
        # Kullanıcı bilgileri
        user_info = data.get('user_info', {})
        crop_info = data.get('crop_info', {})
        irrigation_system = data.get('irrigation_system', {})
        sensor_data = data.get('sensor_data', {})
        
        # Zorunlu alanları kontrol et
        field_area = user_info.get('field_area')
        if not field_area or field_area <= 0:
            return jsonify({'error': 'Geçerli bir tarla alanı giriniz'}), 400
        
        # Sensör verilerini doğrula
        sensor_validation = CalculationUtils.validate_sensor_data(sensor_data)
        if not sensor_validation['is_valid']:
            return jsonify({
                'error': 'Sensör verileri geçersiz',
                'details': sensor_validation['errors']
            }), 400
        
        # Hava durumu verilerini al
        lat = user_info.get('latitude', Config.DEFAULT_LOCATION['lat'])
        lng = user_info.get('longitude', Config.DEFAULT_LOCATION['lng'])
        print(f"🌍 Konum: {lat}, {lng}")
        
        weather_data = weather_api.get_current_weather(lat, lng)
        print(f"🌤️ Hava durumu API sonucu: {weather_data}")
        
        # Sensör verileri ile hava durumu verilerini birleştir
        combined_weather = {
            'temperature': sensor_data.get('temperature', weather_data['temperature']),
            'humidity': sensor_data.get('humidity', weather_data['humidity']),
            'wind_speed': sensor_data.get('wind_speed', weather_data['wind_speed']),
            'solar_radiation': weather_data.get('solar_radiation', 15)
        }
        
        print(f"🔄 Birleştirilmiş hava durumu: {combined_weather}")
        
        # ET0 hesaplama
        et0 = irrigation_model.calculate_et0_penman_monteith(
            combined_weather['temperature'],
            combined_weather['humidity'],
            combined_weather['wind_speed'],
            combined_weather['solar_radiation']
        )
        
        # Bitki katsayısı
        crop_type = crop_info.get('crop_type', 'wheat')
        growth_stage = crop_info.get('growth_stage', 'mid_season')
        kc = crop_db.get_crop_coefficient(crop_type, growth_stage)
        
        # Sulama verimliliği hesaplama
        irrigation_type = irrigation_system.get('type', 'drip')
        system_efficiency = irrigation_system.get('efficiency', 85) / 100
        
        # Su ihtiyacı hesaplama
        water_requirement = irrigation_model.calculate_crop_water_requirement(
            et0, kc, field_area, system_efficiency
        )
        
        # Toprak nemi düzeltmesi
        soil_moisture = sensor_data.get('soil_moisture', 50)
        optimal_conditions = crop_db.get_optimal_conditions(crop_type)
        adjusted_water_need = irrigation_model.soil_moisture_adjustment(
            water_requirement['actual_water_need_liters'],
            soil_moisture,
            optimal_conditions['soil_moisture']
        )
        
        # Düzeltilmiş değerleri güncelle
        water_requirement['actual_water_need_liters'] = adjusted_water_need
        water_requirement['water_need_m3'] = adjusted_water_need / 1000
        water_requirement['weekly_water_need_m3'] = water_requirement['water_need_m3'] * 7
        
        # Sulama programı hesaplama
        flow_rate = irrigation_system.get('flow_rate', 10)
        irrigation_schedule = irrigation_model.calculate_irrigation_schedule(
            water_requirement['water_need_m3'], 
            flow_rate
        )
        
        # Maliyet analizi
        cost_analysis = CalculationUtils.calculate_water_cost(
            water_requirement['water_need_m3']
        )
        
        # Durum validasyonu
        crop_validation = crop_db.validate_conditions(
            crop_type, 
            combined_weather['temperature'], 
            soil_moisture
        )
        
        # Öneriler oluştur
        recommendations = irrigation_model.generate_recommendations(
            water_requirement, 
            soil_moisture,
            field_area
        )
        
        # Uyarıları ekle
        if crop_validation['warnings']:
            recommendations.extend(crop_validation['warnings'])
        
        if sensor_validation['warnings']:
            recommendations.extend(sensor_validation['warnings'])
        
        # Yanıt oluştur
        result = {
            'success': True,
            'calculation_time': datetime.now().isoformat(),
            'input_summary': {
                'field_area_m2': field_area,
                'crop_type': crop_type,
                'growth_stage': growth_stage,
                'irrigation_type': irrigation_type,
                'et0_mm_day': round(et0, 2),
                'kc_coefficient': kc
            },
            'weather_data': {
                **combined_weather,
                'source': weather_data.get('source', 'api'),
                'description': weather_data.get('description', 'Hava durumu'),
                'location': f"{lat:.4f}°N, {lng:.4f}°E"
            },
            'water_requirement': water_requirement,
            'irrigation_schedule': irrigation_schedule,
            'cost_analysis': cost_analysis,
            'recommendations': recommendations,
            'crop_status': crop_validation,
            'sensor_status': sensor_validation
        }
        
        # Hesaplama sonucunu geçmişe kaydet
        try:
            user_data = {
                'user_info': user_info,
                'crop_info': crop_info,
                'irrigation_system': irrigation_system,
                'sensor_data': sensor_data
            }
            history_manager.save_calculation(user_data, result)
            app.logger.info("✅ Hesaplama geçmişe kaydedildi")
        except Exception as save_error:
            app.logger.error(f"⚠️ Geçmiş kaydetme hatası: {save_error}")
            # Kayıt hatası ana işlemi etkilemez
        
        return jsonify(result)
        
    except Exception as e:
        app.logger.error(f"Hesaplama hatası: {e}")
        app.logger.error(traceback.format_exc())
        return jsonify({
            'error': 'Hesaplama sırasında hata oluştu',
            'details': str(e)
        }), 500

@app.route('/api/test', methods=['GET'])
def test_api():
    """
    API test endpoint'i
    """
    return jsonify({
        'success': True,
        'message': 'API çalışıyor',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/debug-info', methods=['GET'])
def debug_info():
    """
    Debug bilgileri
    """
    return jsonify({
        'irrigation_model': 'OK',
        'crop_database': 'OK',
        'weather_api': 'OK',
        'available_crops': crop_db.get_available_crops(),
        'growth_stages': crop_db.get_growth_stages()
    })

@app.route('/api/weather', methods=['POST'])
def get_weather():
    """
    Hava durumu verileri API endpoint'i
    """
    try:
        data = request.get_json()
        lat = data.get('latitude', Config.DEFAULT_LOCATION['lat'])
        lng = data.get('longitude', Config.DEFAULT_LOCATION['lng'])
        
        weather_data = weather_api.get_current_weather(lat, lng)
        
        return jsonify({
            'success': True,
            **weather_data
        })
        
    except Exception as e:
        app.logger.error(f"Hava durumu hatası: {e}")
        return jsonify({
            'error': 'Hava durumu verisi alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/crop-info/<crop_type>')
def get_crop_info(crop_type):
    """
    Belirtilen bitki türü için bilgi al
    """
    try:
        crop_info = crop_db.get_crop_info(crop_type)
        
        if not crop_info:
            return jsonify({'error': 'Bitki türü bulunamadı'}), 404
        
        return jsonify({
            'success': True,
            'crop_type': crop_type,
            'crop_info': crop_info,
            'growth_stages': crop_db.get_growth_stages(),
            'optimal_conditions': crop_db.get_optimal_conditions(crop_type)
        })
        
    except Exception as e:
        app.logger.error(f"Bitki bilgisi hatası: {e}")
        return jsonify({
            'error': 'Bitki bilgisi alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/forecast/<int:days>')
def get_weather_forecast(days):
    """
    Hava durumu tahmini
    """
    try:
        # Request parametrelerinden konum al
        lat = request.args.get('lat', Config.DEFAULT_LOCATION['lat'], type=float)
        lng = request.args.get('lng', Config.DEFAULT_LOCATION['lng'], type=float)
        
        # Gün sayısını sınırla
        days = min(max(days, 1), 7)
        
        forecast_data = weather_api.get_forecast(lat, lng, days)
        
        return jsonify({
            'success': True,
            'days': days,
            'forecast': forecast_data
        })
        
    except Exception as e:
        app.logger.error(f"Hava durumu tahmini hatası: {e}")
        return jsonify({
            'error': 'Hava durumu tahmini alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/irrigation-calendar', methods=['POST'])
def generate_irrigation_calendar():
    """
    Sulama takvimi oluştur
    """
    try:
        data = request.get_json()
        
        start_date_str = data.get('start_date', datetime.now().strftime('%Y-%m-%d'))
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
        
        crop_type = data.get('crop_type', 'wheat')
        field_area = data.get('field_area', 1000)
        days = data.get('days', 30)
        
        calendar = CalculationUtils.generate_irrigation_calendar(
            start_date, crop_type, field_area, days
        )
        
        return jsonify({
            'success': True,
            'calendar': calendar,
            'start_date': start_date_str,
            'crop_type': crop_type,
            'field_area': field_area
        })
        
    except Exception as e:
        app.logger.error(f"Takvim oluşturma hatası: {e}")
        return jsonify({
            'error': 'Sulama takvimi oluşturulamadı',
            'details': str(e)
        }), 500

@app.errorhandler(404)
def not_found(error):
    """404 hata sayfası"""
    return jsonify({'error': 'Sayfa bulunamadı'}), 404

@app.errorhandler(500)
def internal_error(error):
    """500 hata sayfası"""
    return jsonify({'error': 'Sunucu hatası'}), 500

@app.route('/api/city-soil-types/<city>')
def get_city_soil_types(city):
    """
    Belirtilen şehir için yaygın toprak tiplerini döndür
    """
    try:
        from data_sources.turkey_data import TurkeyData
        
        # Şehir adını normalize et
        city_normalized = city.lower().strip()
        
        # Şehrin toprak tiplerini al
        city_soil_mapping = TurkeyData.get_city_soil_types()
        
        if city_normalized not in city_soil_mapping:
            return jsonify({
                'error': f'Şehir bulunamadı: {city}',
                'available_cities': list(city_soil_mapping.keys())
            }), 404
        
        city_soil_types = city_soil_mapping[city_normalized]
        
        # Toprak tipi detaylarını al
        soil_details = []
        for soil_type in city_soil_types:
            soil_properties = TurkeyData.get_soil_properties(soil_type)
            if soil_properties:
                soil_details.append({
                    'type': soil_type,
                    'name': soil_properties.get('name', soil_type),
                    'efficiency': soil_properties.get('irrigation_efficiency', 0.75),
                    'description': soil_properties.get('description', 'Açıklama mevcut değil')
                })
        
        return jsonify({
            'success': True,
            'city': city.title(),
            'city_normalized': city_normalized,
            'soil_types': city_soil_types,
            'soil_details': soil_details,
            'total_types': len(city_soil_types)
        })
        
    except Exception as e:
        app.logger.error(f"Şehir-toprak eşleştirme hatası: {e}")
        return jsonify({
            'error': 'Şehir toprak tipları alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/all-soil-types')
def get_all_soil_types():
    """
    Tüm toprak tiplerini ve özelliklerini döndür
    """
    try:
        from data_sources.turkey_data import TurkeyData
        
        # Tüm toprak tiplerini al
        all_soil_types = {}
        
        # Bilinen toprak tiplerini kontrol et
        known_soil_types = [
            'tınlı', 'killi', 'kumlu', 'siltli', 'alluviyal', 'cernozem', 
            'kestane', 'akdeniz_kirmiisi', 'kahverengi_orman', 'kolluval',
            'hidromorf', 'regosol', 'rendzina', 'solonetz', 'soloncak',
            'vertisol', 'organik', 'volkanik', 'kirecsiz_kahverengi',
            'kirec_topraklari', 'step', 'yuksek_dag', 'kumlu_tinli',
            'killi_tinli', 'siltli_tinli', 'kumlu_killi', 'siltli_killi', 'turba_tinli'
        ]
        
        for soil_type in known_soil_types:
            properties = TurkeyData.get_soil_properties(soil_type)
            if properties:
                all_soil_types[soil_type] = properties
        
        return jsonify({
            'success': True,
            'total_types': len(all_soil_types),
            'soil_types': all_soil_types
        })
        
    except Exception as e:
        app.logger.error(f"Tüm toprak tipleri hatası: {e}")
        return jsonify({
            'error': 'Toprak tipleri alınamadı',
            'details': str(e)
        }), 500

# Geçmiş kayıtları yönetimi
@app.route('/api/history', methods=['GET'])
def get_history():
    """Geçmiş hesaplama kayıtlarını getir"""
    try:
        limit = request.args.get('limit', 10, type=int)
        recent_calculations = history_manager.get_recent_calculations(limit)
        
        return jsonify({
            'success': True,
            'total': len(recent_calculations),
            'calculations': recent_calculations
        })
        
    except Exception as e:
        app.logger.error(f"Geçmiş alma hatası: {e}")
        return jsonify({
            'error': 'Geçmiş kayıtları alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/history/stats', methods=['GET'])
def get_history_stats():
    """Geçmiş istatistiklerini getir"""
    try:
        stats = history_manager.get_statistics()
        return jsonify({
            'success': True,
            'statistics': stats
        })
        
    except Exception as e:
        app.logger.error(f"İstatistik alma hatası: {e}")
        return jsonify({
            'error': 'İstatistikler alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/history/<record_id>', methods=['GET'])
def get_history_record(record_id):
    """Belirli bir kaydı getir"""
    try:
        record = history_manager.get_calculation_by_id(record_id)
        
        if record:
            return jsonify({
                'success': True,
                'record': record
            })
        else:
            return jsonify({
                'error': 'Kayıt bulunamadı'
            }), 404
            
    except Exception as e:
        app.logger.error(f"Kayıt alma hatası: {e}")
        return jsonify({
            'error': 'Kayıt alınamadı',
            'details': str(e)
        }), 500

@app.route('/api/history/<record_id>', methods=['DELETE'])
def delete_history_record(record_id):
    """Belirli bir kaydı sil"""
    try:
        success = history_manager.delete_calculation(record_id)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Kayıt başarıyla silindi'
            })
        else:
            return jsonify({
                'error': 'Kayıt silinemedi'
            }), 400
            
    except Exception as e:
        app.logger.error(f"Kayıt silme hatası: {e}")
        return jsonify({
            'error': 'Kayıt silinemedi',
            'details': str(e)
        }), 500

@app.route('/api/history/export', methods=['GET'])
def export_history():
    """Geçmişi dışa aktar"""
    try:
        format_type = request.args.get('format', 'json')
        file_path = history_manager.export_history(format_type)
        
        if file_path:
            return jsonify({
                'success': True,
                'file_path': file_path,
                'message': 'Geçmiş başarıyla dışa aktarıldı'
            })
        else:
            return jsonify({
                'error': 'Dışa aktarma başarısız'
            }), 500
            
    except Exception as e:
        app.logger.error(f"Dışa aktarma hatası: {e}")
        return jsonify({
            'error': 'Dışa aktarma hatası',
            'details': str(e)
        }), 500

if __name__ == '__main__':
    print("🌱 DSI Sulama AI başlatılıyor...")
    print("📍 Uygulama: http://localhost:5000")
    print("📊 TAGEM suET metodolojisi ile geliştirilmiştir")
    print("🐛 Debug modu: Aktif")
    print("-" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
