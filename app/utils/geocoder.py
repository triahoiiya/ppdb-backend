"""
Geocoding utility menggunakan OpenStreetMap Nominatim (gratis, tanpa API key)
"""
import math
import urllib.request
import urllib.parse
import json
import logging

logger = logging.getLogger(__name__)

# ── Koordinat sekolah (update sesuai lokasi sekolah) ─────────────────────
SEKOLAH_LAT = -6.9175  # Ganti dengan koordinat sekolah yang sebenarnya
SEKOLAH_LON = 107.6191

def geocode_alamat(alamat: str, desa: str, kecamatan: str, kabupaten: str, provinsi: str) -> tuple[float, float] | None:
    """
    Konversi alamat ke koordinat lat/lon menggunakan Nominatim.
    Returns (lat, lon) atau None jika gagal.
    """
    query = f"{desa}, {kecamatan}, {kabupaten}, {provinsi}, Indonesia"
    params = urllib.parse.urlencode({
        "q": query,
        "format": "json",
        "limit": 1,
        "countrycodes": "id",
    })
    url = f"https://nominatim.openstreetmap.org/search?{params}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PPDB-School-App/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read())
            if data:
                return float(data[0]["lat"]), float(data[0]["lon"])
    except Exception as e:
        logger.warning(f"Geocoding gagal untuk '{query}': {e}")
    return None

def hitung_jarak_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Hitung jarak antara dua koordinat menggunakan Haversine formula.
    Returns jarak dalam km.
    """
    R = 6371  # Radius bumi dalam km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return round(R * c, 2)

def get_jarak_ke_sekolah(desa: str, kecamatan: str, kabupaten: str, provinsi: str, alamat: str = "") -> dict:
    """
    Geocode alamat siswa dan hitung jarak ke sekolah.
    Returns dict dengan lat, lon, jarak_km.
    """
    coords = geocode_alamat(alamat, desa, kecamatan, kabupaten, provinsi)
    if coords:
        lat, lon = coords
        jarak = hitung_jarak_km(lat, lon, SEKOLAH_LAT, SEKOLAH_LON)
        return {"latitude": lat, "longitude": lon, "jarak_km": jarak}
    return {"latitude": None, "longitude": None, "jarak_km": None}
