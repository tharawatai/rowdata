"""
Unit Tests for Weather Service
"""

import pytest
import os
from app.weather_service import WeatherService


@pytest.fixture
def weather_service():
    """إنشاء instance من WeatherService للاختبار"""
    api_key = os.getenv("OPENWEATHER_API_KEY", "test_api_key")
    return WeatherService(
        api_key=api_key,
        default_language="ar",
        default_units="metric"
    )


def test_weather_service_init(weather_service):
    """اختبار تهيئة WeatherService"""
    assert weather_service is not None
    assert weather_service.default_language == "ar"
    assert weather_service.default_units == "metric"


def test_latlon_to_tile(weather_service):
    """اختبار تحويل الإحداثيات إلى tile"""
    lat, lon = 16.0886, 44.9434
    zoom = 6
    x, y = weather_service.latlon_to_tile(lat, lon, zoom)
    
    assert isinstance(x, int)
    assert isinstance(y, int)
    assert x >= 0
    assert y >= 0


@pytest.mark.skip(reason="يتطلب API key صحيح واتصال بالإنترنت")
def test_get_current_weather(weather_service):
    """اختبار جلب الطقس الحالي"""
    lat, lon = 16.0886, 44.9434
    data = weather_service.get_current_weather(lat, lon)
    
    assert isinstance(data, dict)
    # إضافة المزيد من التحقق حسب الحاجة


@pytest.mark.skip(reason="يتطلب API key صحيح واتصال بالإنترنت")
def test_get_current_weather_formatted(weather_service):
    """اختبار جلب الطقس الحالي بصيغة منظمة"""
    lat, lon = 16.0886, 44.9434
    data = weather_service.get_current_weather_formatted(lat, lon)
    
    assert isinstance(data, dict)
    assert "temperature" in data or len(data) == 0




