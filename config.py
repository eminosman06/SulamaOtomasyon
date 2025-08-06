import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask konfigürasyonu
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # Veritabanı konfigürasyonu (opsiyonel)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///irrigation.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # API Anahtarları
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY') or 'demo-key'
    
    # Uygulama ayarları
    DEFAULT_LOCATION = {
        'lat': 39.9334,  # Ankara
        'lng': 32.8597
    }
    
    # Sensör varsayılan değerleri
    DEFAULT_SENSOR_VALUES = {
        'soil_moisture': 50,      # %
        'temperature': 25,        # °C
        'humidity': 60,           # %
        'light_intensity': 70,    # %
        'wind_speed': 5           # km/h
    }
    
    # Bitki katsayıları (Kc değerleri)
    CROP_COEFFICIENTS = {
        'wheat': {
            'initial': 0.4,
            'development': 0.7,
            'mid_season': 1.15,
            'late_season': 0.4
        },
        'corn': {
            'initial': 0.3,
            'development': 0.7,
            'mid_season': 1.2,
            'late_season': 0.6
        },
        'tomato': {
            'initial': 0.6,
            'development': 0.8,
            'mid_season': 1.15,
            'late_season': 0.8
        },
        'potato': {
            'initial': 0.5,
            'development': 0.75,
            'mid_season': 1.15,
            'late_season': 0.75
        },
        'rice': {
            'initial': 1.05,
            'development': 1.2,
            'mid_season': 1.2,
            'late_season': 0.9
        }
    }
