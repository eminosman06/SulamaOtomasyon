"""
Sulama Geçmişi Yönetim Modülü
Kullanıcı hesaplama kayıtlarını yönetir
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
import traceback

class HistoryManager:
    """Sulama hesaplama geçmişini yönetir"""
    
    def __init__(self, data_dir: str = "data"):
        """
        Args:
            data_dir (str): Veri dosyalarının saklanacağı klasör
        """
        self.data_dir = data_dir
        self.history_file = os.path.join(data_dir, "irrigation_history.json")
        self.ensure_data_directory()
    
    def ensure_data_directory(self):
        """Data klasörünün var olduğundan emin olur"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            print(f"📁 Veri klasörü oluşturuldu: {self.data_dir}")
    
    def save_calculation(self, user_data: Dict[str, Any], calculation_result: Dict[str, Any]) -> bool:
        """
        Sulama hesaplama sonucunu kaydet
        
        Args:
            user_data (dict): Kullanıcı girdi verileri
            calculation_result (dict): Hesaplama sonuçları
            
        Returns:
            bool: Kayıt başarılı mı
        """
        try:
            # Geçmiş kayıtları yükle
            history = self.load_history()
            
            # Yeni kayıt oluştur
            record = {
                "id": self.generate_record_id(),
                "timestamp": datetime.now().isoformat(),
                "date": datetime.now().strftime("%Y-%m-%d"),
                "time": datetime.now().strftime("%H:%M:%S"),
                "user_data": user_data,
                "results": calculation_result,
                "summary": self.create_summary(user_data, calculation_result)
            }
            
            # Kayıt listesinin başına ekle (en yeni en üstte)
            history.insert(0, record)
            
            # Maksimum 1000 kayıt tut (eski kayıtları sil)
            if len(history) > 1000:
                history = history[:1000]
            
            # Dosyaya kaydet
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
            
            print(f"💾 Kayıt başarıyla kaydedildi: {record['id']}")
            return True
            
        except Exception as e:
            print(f"❌ Kayıt kaydedilemedi: {e}")
            print(traceback.format_exc())
            return False
    
    def load_history(self) -> List[Dict[str, Any]]:
        """
        Geçmiş kayıtları yükle
        
        Returns:
            list: Kayıt listesi
        """
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return []
        except Exception as e:
            print(f"❌ Geçmiş kayıtlar yüklenemedi: {e}")
            return []
    
    def get_recent_calculations(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Son hesaplamaları getir
        
        Args:
            limit (int): Maksimum kayıt sayısı
            
        Returns:
            list: Son kayıtlar
        """
        history = self.load_history()
        return history[:limit]
    
    def get_calculations_by_date(self, date: str) -> List[Dict[str, Any]]:
        """
        Belirli bir tarihteki hesaplamaları getir
        
        Args:
            date (str): Tarih (YYYY-MM-DD formatında)
            
        Returns:
            list: O tarihteki kayıtlar
        """
        history = self.load_history()
        return [record for record in history if record.get('date') == date]
    
    def get_calculation_by_id(self, record_id: str) -> Optional[Dict[str, Any]]:
        """
        ID'ye göre kayıt getir
        
        Args:
            record_id (str): Kayıt ID'si
            
        Returns:
            dict: Kayıt verisi veya None
        """
        history = self.load_history()
        for record in history:
            if record.get('id') == record_id:
                return record
        return None
    
    def delete_calculation(self, record_id: str) -> bool:
        """
        Kayıt sil
        
        Args:
            record_id (str): Silinecek kayıt ID'si
            
        Returns:
            bool: Silme işlemi başarılı mı
        """
        try:
            history = self.load_history()
            original_count = len(history)
            
            # Belirtilen ID'li kayıtları filtrele
            history = [record for record in history if record.get('id') != record_id]
            
            if len(history) < original_count:
                # Dosyaya kaydet
                with open(self.history_file, 'w', encoding='utf-8') as f:
                    json.dump(history, f, ensure_ascii=False, indent=2)
                
                print(f"🗑️ Kayıt silindi: {record_id}")
                return True
            else:
                print(f"⚠️ Silinecek kayıt bulunamadı: {record_id}")
                return False
                
        except Exception as e:
            print(f"❌ Kayıt silinemedi: {e}")
            return False
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Geçmiş istatistikleri getir
        
        Returns:
            dict: İstatistik verileri
        """
        try:
            history = self.load_history()
            
            if not history:
                return {
                    "total_calculations": 0,
                    "last_calculation": None,
                    "most_used_crop": None,
                    "average_field_size": 0,
                    "total_water_saved": 0
                }
            
            # Temel istatistikler
            total_calculations = len(history)
            last_calculation = history[0].get('timestamp') if history else None
            
            # En çok kullanılan bitki
            crop_counts = {}
            field_sizes = []
            total_water = 0
            
            for record in history:
                user_data = record.get('user_data', {})
                results = record.get('results', {})
                
                # Bitki türü sayımı
                crop_type = user_data.get('crop_info', {}).get('crop_type', 'bilinmiyor')
                crop_counts[crop_type] = crop_counts.get(crop_type, 0) + 1
                
                # Tarla büyüklüğü
                field_area = user_data.get('user_info', {}).get('field_area', 0)
                if field_area > 0:
                    field_sizes.append(field_area)
                
                # Su miktarı
                water_req = results.get('water_requirement', {})
                daily_water = water_req.get('daily_water_need_liters', 0)
                if daily_water > 0:
                    total_water += daily_water
            
            most_used_crop = max(crop_counts.items(), key=lambda x: x[1])[0] if crop_counts else None
            average_field_size = sum(field_sizes) / len(field_sizes) if field_sizes else 0
            
            return {
                "total_calculations": total_calculations,
                "last_calculation": last_calculation,
                "most_used_crop": most_used_crop,
                "average_field_size": round(average_field_size, 2),
                "total_water_calculated": round(total_water, 2),
                "unique_crops": len(crop_counts),
                "crop_distribution": crop_counts
            }
            
        except Exception as e:
            print(f"❌ İstatistikler hesaplanamadı: {e}")
            return {}
    
    def generate_record_id(self) -> str:
        """
        Yeni kayıt için benzersiz ID oluştur
        
        Returns:
            str: Benzersiz ID
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"SUL_{timestamp}"
    
    def create_summary(self, user_data: Dict[str, Any], calculation_result: Dict[str, Any]) -> Dict[str, str]:
        """
        Kayıt için özet bilgi oluştur
        
        Args:
            user_data (dict): Kullanıcı verileri
            calculation_result (dict): Hesaplama sonuçları
            
        Returns:
            dict: Özet bilgiler
        """
        try:
            user_info = user_data.get('user_info', {})
            crop_info = user_data.get('crop_info', {})
            irrigation_system = user_data.get('irrigation_system', {})
            
            water_req = calculation_result.get('water_requirement', {})
            cost_analysis = calculation_result.get('cost_analysis', {})
            
            return {
                "user_name": user_info.get('name', 'Anonim'),
                "crop_type": crop_info.get('crop_type', 'Bilinmiyor'),
                "field_area": f"{user_info.get('field_area', 0)} m²",
                "daily_water_need": f"{water_req.get('daily_water_need_liters', 0):.1f} L/gün",
                "monthly_cost": f"{cost_analysis.get('monthly_cost_tl', 0):.2f} TL/ay",
                "irrigation_type": irrigation_system.get('type', 'Bilinmiyor'),
                "location": f"{user_info.get('latitude', 0):.2f}, {user_info.get('longitude', 0):.2f}"
            }
            
        except Exception as e:
            print(f"❌ Özet oluşturulamadı: {e}")
            return {"error": "Özet oluşturulamadı"}
    
    def export_history(self, format_type: str = "json") -> str:
        """
        Geçmişi dışa aktar
        
        Args:
            format_type (str): Dışa aktarma formatı (json, csv)
            
        Returns:
            str: Dışa aktarılan dosya yolu
        """
        try:
            history = self.load_history()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            if format_type.lower() == "json":
                export_file = os.path.join(self.data_dir, f"sulama_gecmisi_{timestamp}.json")
                with open(export_file, 'w', encoding='utf-8') as f:
                    json.dump(history, f, ensure_ascii=False, indent=2)
                
            elif format_type.lower() == "csv":
                import csv
                export_file = os.path.join(self.data_dir, f"sulama_gecmisi_{timestamp}.csv")
                
                with open(export_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    
                    # Başlıkları yaz
                    writer.writerow([
                        'Tarih', 'Saat', 'Kullanıcı', 'Bitki Türü', 'Tarla Alanı',
                        'Günlük Su İhtiyacı', 'Aylık Maliyet', 'Sulama Türü', 'Konum'
                    ])
                    
                    # Verileri yaz
                    for record in history:
                        summary = record.get('summary', {})
                        writer.writerow([
                            record.get('date', ''),
                            record.get('time', ''),
                            summary.get('user_name', ''),
                            summary.get('crop_type', ''),
                            summary.get('field_area', ''),
                            summary.get('daily_water_need', ''),
                            summary.get('monthly_cost', ''),
                            summary.get('irrigation_type', ''),
                            summary.get('location', '')
                        ])
            
            print(f"📤 Geçmiş dışa aktarıldı: {export_file}")
            return export_file
            
        except Exception as e:
            print(f"❌ Dışa aktarma hatası: {e}")
            return ""
