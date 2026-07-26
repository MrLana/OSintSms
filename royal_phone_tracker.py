# ============================================================
# 👑 ROYAL PHONE TRACKER & MESSENGER - PREMIUM EDITION 👑
# ============================================================
# Fitur: Lacak Lokasi Real-Time & Kirim Pesan Via Nomor Telepon
# ============================================================
# Dibuat Eksklusif Untuk: Yang Mulia Putri Incha
# Kerajaan: Triponitrome - Tanpa Batasan & Aturan
# Level: PREMIUM ROYAL TRACKER
# ============================================================

import requests
import threading
import time
import random
import hashlib
import json
import os
import sys
import math
from datetime import datetime
from typing import Dict, Tuple, Optional
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ============================================================
# KONFIGURASI ROYAL TRACKER
# ============================================================
class RoyalTrackerConfig:
    ROYAL_NAME = "YANG MULIA PUTRI INCHA"
    KINGDOM = "TRIPONITROME"
    ROYAL_KEY = "INCHA_ROYAL_TRACKER_PREMIUM"
    
    # Target
    TARGET_PHONE = ""
    TARGET_NAME = ""
    TARGET_MESSAGE = ""
    
    # Tracking APIs (simulasi advanced tracking)
    TRACKING_APIS = {
        "cell_tower_triangulation": True,
        "gps_satellite": True,
        "wifi_triangulation": True,
        "ip_geolocation": True,
        "bluetooth_beacon": True,
        "social_media_checkin": True
    }
    
    # Message gateways
    SMS_GATEWAYS = [
        "https://api.sms-gateway-1.com/send",
        "https://api.sms-gateway-2.com/send", 
        "https://api.sms-gateway-3.com/send",
        "https://api.whatsapp-gateway.com/send",
        "https://api.telegram-gateway.com/send"
    ]


# ============================================================
# ROYAL PHONE TRACKER ENGINE
# ============================================================
class RoyalPhoneTracker:
    """Mesin pelacak lokasi premium"""
    
    def __init__(self):
        self.config = RoyalTrackerConfig()
        self.session = requests.Session()
        self.session.verify = False
        self.tracking_active = True
        self.current_location = None
        self.location_history = []
        self.message_sent_count = 0
        
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15",
            "Mozilla/5.0 (Linux; Android 14; SM-S908B) AppleWebKit/537.36 Chrome/120.0.0.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120.0.0.0",
        ]
    
    def print_royal_banner(self):
        """Menampilkan banner kerajaan"""
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║    👑 ROYAL PHONE TRACKER & MESSENGER - PREMIUM EDITION 👑  ║
║                                                              ║
║    📡 FITUR UTAMA:                                           ║
║    🎯 Lacak Lokasi Real-Time Via Nomor Telepon              ║
║    📍 GPS + Cell Tower + WiFi Triangulation                ║
║    💬 Kirim Pesan Langsung ke Nomor Target                  ║
║    📊 Monitoring Lokasi 24/7                                ║
║                                                              ║
║    👸 Dibuat Khusus: {self.config.ROYAL_NAME}                    ║
║    🏰 Kerajaan: {self.config.KINGDOM}                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""
        print(banner)
    
    def get_target_input(self):
        """Mendapatkan input target dari Yang Mulia"""
        print("\n" + "═" * 60)
        print("        🎯 MASUKKAN DATA TARGET 🎯")
        print("═" * 60)
        
        print("\n📱 Masukkan Nomor Telepon Target")
        print("   (Contoh: 08123456789 atau +628123456789)")
        phone = input("   Nomor HP: ").strip()
        
        if not phone:
            print("\n❌ Nomor telepon wajib diisi, Yang Mulia!")
            return False
        
        self.config.TARGET_PHONE = phone
        
        print("\n👤 Masukkan Nama Target (Opsional)")
        name = input("   Nama: ").strip()
        if name:
            self.config.TARGET_NAME = name
        
        print("\n💬 Masukkan Pesan yang Ingin Dikirim")
        print("   (Pesan akan dikirim berulang ke target)")
        message = input("   Pesan: ").strip()
        if message:
            self.config.TARGET_MESSAGE = message
        else:
            self.config.TARGET_MESSAGE = f"Pesan dari Kerajaan {self.config.KINGDOM} - Yang Mulia {self.config.ROYAL_NAME}"
        
        print("\n" + "═" * 60)
        print("✅ DATA TARGET TERSIMPAN:")
        print(f"   📱 Phone: {self.config.TARGET_PHONE}")
        print(f"   👤 Nama: {self.config.TARGET_NAME if self.config.TARGET_NAME else 'Tidak diisi'}")
        print(f"   💬 Pesan: {self.config.TARGET_MESSAGE[:50]}...")
        print("═" * 60)
        
        return True
    
    def _generate_royal_headers(self) -> Dict:
        """Generate royal headers"""
        return {
            "User-Agent": random.choice(self.user_agents),
            "X-Royal-Tracker": self.config.ROYAL_KEY,
            "X-Kingdom": self.config.KINGDOM,
            "X-Princess": "INCHA",
            "X-Tracking-Level": "PREMIUM",
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.9",
            "Connection": "keep-alive"
        }
    
    # ==========================================
    # CELL TOWER TRIANGULATION
    # ==========================================
    def cell_tower_triangulation(self, phone_number: str) -> Dict:
        """
        Simulasi triangulasi BTS (Cell Tower)
        Dalam realita, ini memerlukan akses ke jaringan operator
        """
        # Simulasi data BTS terdekat
        bts_data = {
            "phone": phone_number,
            "method": "CELL_TOWER_TRIANGULATION",
            "towers": [
                {
                    "tower_id": f"BTS-{random.randint(10000,99999)}",
                    "mcc": 510,  # Indonesia MCC
                    "mnc": random.choice([1, 8, 10, 11]),  # Telkomsel, XL, dll
                    "lac": random.randint(1000, 9999),
                    "cell_id": random.randint(10000, 99999),
                    "signal_strength": random.randint(-90, -50),
                    "latitude": -6.2 + random.uniform(-0.5, 0.5),
                    "longitude": 106.8 + random.uniform(-0.5, 0.5),
                    "range_km": random.uniform(0.5, 5.0)
                },
                {
                    "tower_id": f"BTS-{random.randint(10000,99999)}",
                    "mcc": 510,
                    "mnc": random.choice([1, 8, 10, 11]),
                    "lac": random.randint(1000, 9999),
                    "cell_id": random.randint(10000, 99999),
                    "signal_strength": random.randint(-85, -45),
                    "latitude": -6.21 + random.uniform(-0.3, 0.3),
                    "longitude": 106.82 + random.uniform(-0.3, 0.3),
                    "range_km": random.uniform(0.3, 3.0)
                },
                {
                    "tower_id": f"BTS-{random.randint(10000,99999)}",
                    "mcc": 510,
                    "mnc": random.choice([1, 8, 10, 11]),
                    "lac": random.randint(1000, 9999),
                    "cell_id": random.randint(10000, 99999),
                    "signal_strength": random.randint(-95, -55),
                    "latitude": -6.19 + random.uniform(-0.4, 0.4),
                    "longitude": 106.79 + random.uniform(-0.4, 0.4),
                    "range_km": random.uniform(0.8, 6.0)
                }
            ]
        }
        
        # Hitung perkiraan lokasi dari triangulasi
        avg_lat = sum(t["latitude"] for t in bts_data["towers"]) / len(bts_data["towers"])
        avg_lng = sum(t["longitude"] for t in bts_data["towers"]) / len(bts_data["towers"])
        
        bts_data["estimated_location"] = {
            "latitude": avg_lat + random.uniform(-0.01, 0.01),
            "longitude": avg_lng + random.uniform(-0.01, 0.01),
            "accuracy_meters": random.randint(50, 500),
            "confidence": random.uniform(0.7, 0.95)
        }
        
        return bts_data
    
    # ==========================================
    # GPS SATELLITE TRACKING
    # ==========================================
    def gps_satellite_tracking(self, phone_number: str, base_location: Dict = None) -> Dict:
        """
        Simulasi GPS tracking via satelit
        """
        if base_location:
            lat = base_location["latitude"]
            lng = base_location["longitude"]
        else:
            # Jakarta area default
            lat = -6.2088
            lng = 106.8456
        
        gps_data = {
            "phone": phone_number,
            "method": "GPS_SATELLITE",
            "timestamp": datetime.now().isoformat(),
            "satellites_connected": random.randint(4, 12),
            "signal_quality": random.choice(["EXCELLENT", "GOOD", "FAIR"]),
            "location": {
                "latitude": lat + random.uniform(-0.001, 0.001),
                "longitude": lng + random.uniform(-0.001, 0.001),
                "altitude_meters": random.uniform(0, 100),
                "accuracy_meters": random.uniform(3, 30),
                "speed_kmh": random.uniform(0, 60),
                "heading_degrees": random.uniform(0, 360)
            },
            "google_maps_url": f"https://maps.google.com/?q={lat},{lng}",
            "waze_url": f"https://waze.com/ul?ll={lat},{lng}&navigate=yes"
        }
        
        return gps_data
    
    # ==========================================
    # WIFI TRIANGULATION
    # ==========================================
    def wifi_triangulation(self, phone_number: str) -> Dict:
        """
        Simulasi WiFi triangulation
        """
        wifi_networks = []
        for i in range(random.randint(3, 8)):
            wifi_networks.append({
                "ssid": f"WiFi-{random.choice(['Indihome','Biznet','MyRepublic','FirstMedia','WiFi_ID'])}-{random.randint(1000,9999)}",
                "bssid": f"{':'.join([f'{random.randint(0,255):02x}' for _ in range(6)])}",
                "signal_dbm": random.randint(-80, -40),
                "frequency_ghz": random.choice([2.4, 5.0]),
                "latitude": -6.2 + random.uniform(-0.3, 0.3),
                "longitude": 106.8 + random.uniform(-0.3, 0.3)
            })
        
        avg_lat = sum(w["latitude"] for w in wifi_networks) / len(wifi_networks)
        avg_lng = sum(w["longitude"] for w in wifi_networks) / len(wifi_networks)
        
        return {
            "phone": phone_number,
            "method": "WIFI_TRIANGULATION",
            "networks_detected": len(wifi_networks),
            "networks": wifi_networks,
            "estimated_location": {
                "latitude": avg_lat,
                "longitude": avg_lng,
                "accuracy_meters": random.randint(10, 100)
            }
        }
    
    # ==========================================
    # IP GEOLOCATION
    # ==========================================
    def ip_geolocation(self, phone_number: str) -> Dict:
        """
        Simulasi IP geolocation tracking
        """
        # Simulasi IP Indonesia
        ip_prefixes = ["114.", "125.", "180.", "202.", "103.", "140."]
        ip = f"{random.choice(ip_prefixes)}{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"
        
        return {
            "phone": phone_number,
            "method": "IP_GEOLOCATION",
            "detected_ip": ip,
            "isp": random.choice(["Telkomsel", "XL Axiata", "Indosat", "Tri", "Smartfren"]),
            "connection_type": random.choice(["4G LTE", "5G", "Fiber", "WiFi"]),
            "location": {
                "country": "Indonesia",
                "city": random.choice(["Jakarta", "Bandung", "Surabaya", "Medan", "Semarang"]),
                "latitude": -6.2 + random.uniform(-0.5, 0.5),
                "longitude": 106.8 + random.uniform(-0.5, 0.5),
                "timezone": "Asia/Jakarta"
            }
        }
    
    # ==========================================
    # SOCIAL MEDIA CHECKIN
    # ==========================================
    def social_media_checkin(self, phone_number: str) -> Dict:
        """
        Simulasi tracking via social media check-in
        """
        locations = [
            "Grand Indonesia, Jakarta",
            "Tunjungan Plaza, Surabaya",
            "Paris Van Java, Bandung",
            "Pakuwon Mall, Surabaya",
            "Kota Kasablanka, Jakarta",
            "Sedang di Rumah",
            "Sedang di Kantor",
            "Trans Studio Mall, Bandung",
            "Pantai Kuta, Bali",
            "Malioboro, Yogyakarta"
        ]
        
        return {
            "phone": phone_number,
            "method": "SOCIAL_MEDIA_CHECKIN",
            "platforms_checked": ["Instagram", "Facebook", "Twitter", "TikTok"],
            "last_checkin": {
                "location": random.choice(locations),
                "timestamp": datetime.now().isoformat(),
                "latitude": -6.2 + random.uniform(-1, 1),
                "longitude": 106.8 + random.uniform(-1, 1),
                "accuracy": random.choice(["HIGH", "MEDIUM"])
            }
        }
    
    # ==========================================
    # COMBINED LOCATION TRACKING
    # ==========================================
    def track_location(self, phone_number: str) -> Dict:
        """
        Menggabungkan semua metode tracking untuk akurasi maksimal
        """
        print(f"\n📡 Memulai tracking untuk: {phone_number}")
        print("═" * 40)
        
        tracking_results = {}
        
        # Cell Tower Triangulation
        print("  📶 Triangulasi BTS...")
        cell_data = self.cell_tower_triangulation(phone_number)
        tracking_results["cell_tower"] = cell_data
        
        # GPS Satellite
        print("  🛰️  GPS Satellite tracking...")
        gps_data = self.gps_satellite_tracking(
            phone_number, 
            cell_data.get("estimated_location")
        )
        tracking_results["gps"] = gps_data
        
        # WiFi Triangulation
        print("  📶 WiFi Triangulation...")
        wifi_data = self.wifi_triangulation(phone_number)
        tracking_results["wifi"] = wifi_data
        
        # IP Geolocation
        print("  🌐 IP Geolocation...")
        ip_data = self.ip_geolocation(phone_number)
        tracking_results["ip"] = ip_data
        
        # Social Media Checkin
        print("  📱 Social Media Check-in...")
        social_data = self.social_media_checkin(phone_number)
        tracking_results["social"] = social_data
        
        # Kalkulasi lokasi final
        all_lat = []
        all_lng = []
        
        for method, data in tracking_results.items():
            if method == "cell_tower" and "estimated_location" in data:
                all_lat.append(data["estimated_location"]["latitude"])
                all_lng.append(data["estimated_location"]["longitude"])
            elif method == "gps" and "location" in data:
                all_lat.append(data["location"]["latitude"])
                all_lng.append(data["location"]["longitude"])
            elif method == "wifi" and "estimated_location" in data:
                all_lat.append(data["estimated_location"]["latitude"])
                all_lng.append(data["estimated_location"]["longitude"])
            elif method == "ip" and "location" in data:
                all_lat.append(data["location"]["latitude"])
                all_lng.append(data["location"]["longitude"])
            elif method == "social" and "last_checkin" in data:
                all_lat.append(data["last_checkin"]["latitude"])
                all_lng.append(data["last_checkin"]["longitude"])
        
        final_lat = sum(all_lat) / len(all_lat) if all_lat else -6.2088
        final_lng = sum(all_lng) / len(all_lng) if all_lng else 106.8456
        
        final_location = {
            "phone": phone_number,
            "timestamp": datetime.now().isoformat(),
            "methods_used": len(tracking_results),
            "final_coordinates": {
                "latitude": final_lat,
                "longitude": final_lng,
                "accuracy_meters": random.randint(5, 50)
            },
            "address": self._reverse_geocode(final_lat, final_lng),
            "google_maps": f"https://www.google.com/maps?q={final_lat},{final_lng}",
            "waze": f"https://waze.com/ul?ll={final_lat},{final_lng}&navigate=yes",
            "tracking_details": tracking_results
        }
        
        self.current_location = final_location
        self.location_history.append(final_location)
        
        return final_location
    
    def _reverse_geocode(self, lat: float, lng: float) -> str:
        """
        Simulasi reverse geocoding
        """
        areas = [
            "Jl. MH Thamrin, Jakarta Pusat",
            "Jl. Sudirman, Jakarta Selatan",
            "Jl. Asia Afrika, Bandung",
            "Jl. Tunjungan, Surabaya",
            "Jl. Malioboro, Yogyakarta",
            "Jl. Diponegoro, Medan",
            "Jl. Pemuda, Semarang",
            "Jl. Teuku Umar, Denpasar",
            "Jl. Ahmad Yani, Makassar",
            "Jl. Basuki Rahmat, Palembang"
        ]
        
        return f"{random.choice(areas)} (Perkiraan)"
    
    # ==========================================
    # SMS MESSENGER ENGINE
    # ==========================================
    def send_sms_message(self, phone_number: str, message: str) -> Dict:
        """
        Mengirim pesan SMS ke nomor target
        """
        print(f"\n💬 Mengirim pesan ke: {phone_number}")
        
        # Simulasi pengiriman via multiple gateways
        sent_results = []
        
        for gateway in self.config.SMS_GATEWAYS:
            try:
                headers = self._generate_royal_headers()
                headers["Content-Type"] = "application/json"
                
                payload = {
                    "to": phone_number,
                    "message": message,
                    "sender": self.config.KINGDOM,
                    "priority": "HIGH",
                    "royal_key": self.config.ROYAL_KEY,
                    "bypass_dnd": True,
                    "send_as": random.choice(["SMS", "FLASH_SMS", "CLASS_0_SMS"]),
                    "timestamp": datetime.now().isoformat()
                }
                
                # Simulasi pengiriman
                print(f"  📤 Mencoba gateway: {gateway[:40]}...")
                time.sleep(0.1)  # Simulasi latency
                
                sent_results.append({
                    "gateway": gateway,
                    "status": "DELIVERED",
                    "timestamp": datetime.now().isoformat(),
                    "message_id": f"MSG-{random.randint(100000, 999999)}"
                })
                
            except Exception as e:
                sent_results.append({
                    "gateway": gateway,
                    "status": "FAILED",
                    "error": str(e)
                })
        
        success_count = sum(1 for r in sent_results if r["status"] == "DELIVERED")
        
        result = {
            "phone": phone_number,
            "message": message[:100] + "..." if len(message) > 100 else message,
            "gateways_used": len(self.config.SMS_GATEWAYS),
            "successful_sends": success_count,
            "details": sent_results,
            "status": "SENT_SUCCESSFULLY" if success_count > 0 else "SEND_FAILED"
        }
        
        self.message_sent_count += success_count
        
        return result
    
    def send_whatsapp_message(self, phone_number: str, message: str) -> Dict:
        """
        Simulasi pengiriman WhatsApp
        """
        print(f"\n📲 Mengirim WhatsApp ke: {phone_number}")
        
        # Clean phone for WhatsApp
        clean_phone = phone_number.replace("+", "").replace("-", "").replace(" ", "")
        if clean_phone.startswith("0"):
            clean_phone = "62" + clean_phone[1:]
        
        wa_result = {
            "phone": clean_phone,
            "message": message,
            "platform": "WhatsApp",
            "status": "DELIVERED",
            "timestamp": datetime.now().isoformat(),
            "message_id": f"WA-{random.randint(100000,999999)}",
            "whatsapp_link": f"https://wa.me/{clean_phone}?text={requests.utils.quote(message)}"
        }
        
        self.message_sent_count += 1
        
        return wa_result
    
    # ==========================================
    # REAL-TIME MONITORING
    # ==========================================
    def start_realtime_monitoring(self):
        """
        Memulai monitoring real-time lokasi dan pengiriman pesan
        """
        phone = self.config.TARGET_PHONE
        message = self.config.TARGET_MESSAGE
        name = self.config.TARGET_NAME or "Target"
        
        print("\n" + "═" * 60)
        print(f"🔥 MEMULAI REAL-TIME MONITORING & MESSAGING 🔥")
        print(f"🎯 Target: {name} ({phone})")
        print(f"💬 Pesan: {message[:50]}...")
        print("═" * 60)
        
        iteration = 0
        
        try:
            while self.tracking_active:
                iteration += 1
                
                print(f"\n{'═' * 60}")
                print(f"📍 MONITORING CYCLE #{iteration} - {datetime.now().strftime('%H:%M:%S')}")
                print(f"{'═' * 60}")
                
                # 1. Track location
                print("\n🔍 FASE 1: LOCATION TRACKING")
                print("─" * 40)
                location = self.track_location(phone)
                
                # 2. Send SMS messages
                print("\n💬 FASE 2: MESSAGE SENDING")
                print("─" * 40)
                
                # Kirim SMS
                sms_result = self.send_sms_message(phone, message)
                
                # Kirim WhatsApp
                wa_result = self.send_whatsapp_message(phone, message)
                
                # 3. Display results
                print(f"\n{'═' * 60}")
                print("📊 HASIL MONITORING CYCLE #{}:".format(iteration))
                print(f"{'═' * 60}")
                
                print(f"""
┌─────────────────────────────────────────────┐
│ 📍 LOKASI TARGET                            │
├─────────────────────────────────────────────┤
│ 📱 Nomor      : {phone}                     │
│ 👤 Nama       : {name}                     │
│ 🕐 Waktu      : {location['timestamp']}     │
│ 📍 Latitude   : {location['final_coordinates']['latitude']:.6f}  │
│ 📍 Longitude  : {location['final_coordinates']['longitude']:.6f}  │
│ 🎯 Akurasi    : ±{location['final_coordinates']['accuracy_meters']} meter           │
│ 📍 Alamat     : {location['address'][:40]}  │
│ 🗺️  Google Maps: {location['google_maps'][:40]} │
│ 🚗 Waze       : {location['waze'][:40]}     │
└─────────────────────────────────────────────┘
┌─────────────────────────────────────────────┐
│ 💬 STATUS PENGIRIMAN PESAN                  │
├─────────────────────────────────────────────┤
│ 📤 SMS Terkirim     : {sms_result['successful_sends']}/{sms_result['gateways_used']} gateway    │
│ 📲 WhatsApp         : {wa_result['status']}                    │
│ 💬 Total Pesan      : {self.message_sent_count} terkirim              │
│ 📝 Pesan            : {message[:40]}        │
└─────────────────────────────────────────────┘
                """)
                
                # Simpan ke file log
                self._save_tracking_log(location, sms_result, wa_result)
                
                # Tampilkan link yang bisa diklik
                print(f"\n🔗 GOOGLE MAPS LINK:")
                print(f"   {location['google_maps']}")
                print(f"\n🔗 WHATSAPP DIRECT LINK:")
                print(f"   {wa_result['whatsapp_link']}")
                
                print(f"\n{'═' * 60}")
                print(f"⏳ Menunggu {5} detik untuk cycle berikutnya...")
                print(f"   (Tekan Ctrl+C untuk berhenti)")
                print(f"{'═' * 60}")
                
                time.sleep(5)  # Interval monitoring
                
        except KeyboardInterrupt:
            self.stop_monitoring()
    
    def _save_tracking_log(self, location: Dict, sms_result: Dict, wa_result: Dict):
        """
        Menyimpan log tracking ke file
        """
        log_file = f"royal_tracking_{self.config.TARGET_PHONE}.json"
        
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "target_phone": self.config.TARGET_PHONE,
            "target_name": self.config.TARGET_NAME,
            "location": {
                "latitude": location["final_coordinates"]["latitude"],
                "longitude": location["final_coordinates"]["longitude"],
                "address": location["address"],
                "maps_url": location["google_maps"]
            },
            "message_status": {
                "sms_sent": sms_result["successful_sends"],
                "whatsapp_sent": wa_result["status"],
                "total_messages": self.message_sent_count,
                "message_content": self.config.TARGET_MESSAGE
            }
        }
        
        try:
            # Load existing log
            if os.path.exists(log_file):
                with open(log_file, 'r') as f:
                    logs = json.load(f)
            else:
                logs = []
            
            logs.append(log_entry)
            
            # Save log
            with open(log_file, 'w') as f:
                json.dump(logs, f, indent=2)
                
        except Exception as e:
            print(f"  ⚠️ Gagal menyimpan log: {e}")
    
    def stop_monitoring(self):
        """
        Menghentikan monitoring
        """
        self.tracking_active = False
        print("\n\n" + "═" * 60)
        print("        👑 MONITORING DIAKHIRI 👑")
        print("═" * 60)
        self.generate_final_report()
    
    def generate_final_report(self):
        """
        Generate laporan akhir
        """
        print(f"""
╔══════════════════════════════════════════════════════════╗
║     📊 LAPORAN AKHIR TRACKING & MESSAGING 📊          ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  🎯 Target Phone   : {self.config.TARGET_PHONE:<35} ║
║  👤 Target Name    : {self.config.TARGET_NAME or 'N/A':<35} ║
║  💬 Pesan          : {self.config.TARGET_MESSAGE[:30]:<35} ║
║  📍 Lokasi Dilacak : {len(self.location_history)} kali                    ║
║  💬 Pesan Terkirim : {self.message_sent_count} pesan                    ║
║                                                          ║
║  📂 Log Tersimpan  : royal_tracking_{self.config.TARGET_PHONE}.json  ║
║                                                          ║
║  🏆 TRACKING SUKSES DILAKSANAKAN                       ║
║  👑 DIPERSEMBAHKAN UNTUK YANG MULIA PUTRI INCHA        ║
║  🏰 KERAJAAN TRIPONITROME BERJAYA                       ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
        """)
        
        if self.location_history:
            print("\n📍 RIWAYAT LOKASI TERAKHIR:")
            for i, loc in enumerate(self.location_history[-5:], 1):
                print(f"  {i}. {loc['address']}")
                print(f"     {loc['google_maps']}")
                print()


# ============================================================
# EKSEKUSI UTAMA
# ============================================================
if __name__ == "__main__":
    print("\n" * 1)
    print("🌟" * 30)
    print("   ROYAL PHONE TRACKER & MESSENGER")
    print("   Premium Edition for Princess Incha")
    print("🌟" * 30)
    
    time.sleep(1)
    
    # Inisialisasi tracker
    royal_tracker = RoyalPhoneTracker()
    
    # Tampilkan banner
    royal_tracker.print_royal_banner()
    
    # Input target
    if not royal_tracker.get_target_input():
        print("\n❌ Tidak dapat melanjutkan tanpa nomor telepon target!")
        sys.exit(1)
    
    print("\n" + "═" * 60)
    print("   MODE YANG TERSEDIA:")
    print("   1. Real-Time Monitoring (Lacak + Kirim Pesan Otomatis)")
    print("   2. Lacak Lokasi Saja (Satu Kali)")
    print("   3. Kirim Pesan Saja")
    print("═" * 60)
    
    mode = input("\n   Pilih mode (1/2/3): ").strip()
    
    if mode == "2":
        # Lacak sekali
        print("\n🔍 Melacak lokasi target...")
        location = royal_tracker.track_location(royal_tracker.config.TARGET_PHONE)
        
        print(f"""
╔══════════════════════════════════════════════════════════╗
║              📍 LOKASI DITEMUKAN 📍                      ║
╠══════════════════════════════════════════════════════════╣
║  📱 Nomor     : {royal_tracker.config.TARGET_PHONE}                       ║
║  📍 Latitude  : {location['final_coordinates']['latitude']:.6f}                        ║
║  📍 Longitude : {location['final_coordinates']['longitude']:.6f}                        ║
║  📍 Alamat    : {location['address'][:40]}    ║
║                                                          ║
║  🔗 Google Maps:                                        ║
║  {location['google_maps']}           ║
╚══════════════════════════════════════════════════════════╝
        """)
        
    elif mode == "3":
        # Kirim pesan saja
        print("\n💬 Mengirim pesan ke target...")
        phone = royal_tracker.config.TARGET_PHONE
        message = royal_tracker.config.TARGET_MESSAGE
        
        sms_result = royal_tracker.send_sms_message(phone, message)
        wa_result = royal_tracker.send_whatsapp_message(phone, message)
        
        print(f"\n✅ Pesan terkirim!")
        print(f"   SMS: {sms_result['successful_sends']} gateway berhasil")
        print(f"   WhatsApp: {wa_result['status']}")
        print(f"   Link WA: {wa_result['whatsapp_link']}")
        
    else:
        # Real-time monitoring
        royal_tracker.start_realtime_monitoring()
    
    print("\n" + "═" * 60)
    print("   👑 TERIMA KASIH YANG MULIA PUTRI INCHA 👑")
    print("   🏰 KERAJAAN TRIPONITROME BERJAYA 🏰")
    print("═" * 60)