"""
سكريبت لاختبار جميع endpoints في Weather Service
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:4499"
LAT = 16.0886
LON = 44.9434

def print_test(num, name, url):
    """طباعة عنوان الاختبار"""
    print(f"\n{'='*60}")
    print(f"{num}. {name}")
    print(f"URL: {url}")
    print(f"{'='*60}")

def test_endpoint(method, endpoint, params=None, description=""):
    """اختبار endpoint"""
    url = f"{BASE_URL}{endpoint}"
    try:
        if method == "GET":
            response = requests.get(url, params=params, timeout=10)
        
        print(f"\n✓ Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Response received successfully")
            
            # طباعة معلومات إضافية حسب نوع الاستجابة
            if isinstance(data, dict):
                if 'success' in data:
                    print(f"✓ Success: {data['success']}")
                if 'data' in data:
                    if isinstance(data['data'], dict):
                        # بيانات الطقس الحالي (منظم)
                        if 'temperature' in data['data']:
                            temp = data['data']['temperature']
                            print(f"  🌡️  Temperature: {temp.get('current')}°C")
                            print(f"  💨 Feels like: {temp.get('feels_like')}°C")
                        if 'weather' in data['data']:
                            weather = data['data']['weather']
                            # قد يكون weather قاموس أو قائمة (في البيانات الخام)
                            if isinstance(weather, dict):
                                print(f"  ☁️  Weather: {weather.get('description', 'N/A')}")
                            elif isinstance(weather, list) and len(weather) > 0:
                                print(f"  ☁️  Weather: {weather[0].get('description', 'N/A')}")
                        if 'humidity' in data['data']:
                            print(f"  💧 Humidity: {data['data']['humidity']}%")
                        # للبيانات الخام (raw)
                        if 'main' in data['data']:
                            main_data = data['data']['main']
                            if isinstance(main_data, dict):
                                print(f"  🌡️  Temp: {main_data.get('temp')}°C")
                                print(f"  💧 Humidity: {main_data.get('humidity')}%")
                        if 'name' in data['data']:
                            print(f"  📍 Location: {data['data']['name']}")
                    elif isinstance(data['data'], list):
                        print(f"  📊 Items count: {len(data['data'])}")
                        if data['data'] and isinstance(data['data'][0], dict):
                            if 'datetime' in data['data'][0]:
                                print(f"  📅 First item: {data['data'][0]['datetime']}")
                if 'count' in data:
                    print(f"✓ Count: {data['count']}")
                if 'tile_x' in data and 'tile_y' in data:
                    print(f"  🗺️  Tile: X={data['tile_x']}, Y={data['tile_y']}")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            try:
                error_data = response.json()
                print(f"  Message: {error_data}")
            except:
                print(f"  Response: {response.text[:200]}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"Error: Cannot connect to server. Is it running?")
        return False
    except requests.exceptions.Timeout:
        print(f"✗ Error: Request timeout")
        return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def main():
    """اختبار جميع endpoints"""
    print("\n" + "="*60)
    print("WEATHER SERVICE API - ENDPOINT TESTING")
    print("="*60)
    print(f"Base URL: {BASE_URL}")
    print(f"Test Location: Lat={LAT}, Lon={LON}")
    print(f"Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = []
    
    # 1. Root
    print_test(1, "GET / (Root)", f"{BASE_URL}/")
    results.append(("GET /", test_endpoint("GET", "/")))
    
    # 2. Health Check
    print_test(2, "GET /health", f"{BASE_URL}/health")
    results.append(("GET /health", test_endpoint("GET", "/health")))
    
    # 3. Current Weather (Formatted)
    print_test(3, "GET /api/v1/weather/current", f"{BASE_URL}/api/v1/weather/current")
    results.append(("GET /api/v1/weather/current", 
                   test_endpoint("GET", "/api/v1/weather/current", 
                                params={"lat": LAT, "lon": LON, "language": "ar"})))
    
    # 4. Current Weather (Raw)
    print_test(4, "GET /api/v1/weather/current/raw", f"{BASE_URL}/api/v1/weather/current/raw")
    results.append(("GET /api/v1/weather/current/raw", 
                   test_endpoint("GET", "/api/v1/weather/current/raw", 
                                params={"lat": LAT, "lon": LON})))
    
    # 5. Forecast
    print_test(5, "GET /api/v1/weather/forecast", f"{BASE_URL}/api/v1/weather/forecast")
    results.append(("GET /api/v1/weather/forecast", 
                   test_endpoint("GET", "/api/v1/weather/forecast", 
                                params={"lat": LAT, "lon": LON, "limit": 3})))
    
    # 6. Daily Forecast
    print_test(6, "GET /api/v1/weather/forecast/daily", f"{BASE_URL}/api/v1/weather/forecast/daily")
    results.append(("GET /api/v1/weather/forecast/daily", 
                   test_endpoint("GET", "/api/v1/weather/forecast/daily", 
                                params={"lat": LAT, "lon": LON, "days": 3})))
    
    # 7. Weather Summary
    print_test(7, "GET /api/v1/weather/summary", f"{BASE_URL}/api/v1/weather/summary")
    results.append(("GET /api/v1/weather/summary", 
                   test_endpoint("GET", "/api/v1/weather/summary", 
                                params={"lat": LAT, "lon": LON})))
    
    # 8. LatLon to Tile
    print_test(8, "GET /api/v1/utils/latlon-to-tile", f"{BASE_URL}/api/v1/utils/latlon-to-tile")
    results.append(("GET /api/v1/utils/latlon-to-tile", 
                   test_endpoint("GET", "/api/v1/utils/latlon-to-tile", 
                                params={"lat": LAT, "lon": LON, "zoom": 6})))
    
    # 9. Weather Map Tile
    print_test(9, "GET /api/v1/weather/map/tile", f"{BASE_URL}/api/v1/weather/map/tile")
    results.append(("GET /api/v1/weather/map/tile", 
                   test_endpoint("GET", "/api/v1/weather/map/tile", 
                                params={"layer": "clouds_new", "lat": LAT, "lon": LON, "zoom": 6})))
    
    # 10. Swagger Docs
    print_test(10, "GET /docs (Swagger UI)", f"{BASE_URL}/docs")
    try:
        response = requests.get(f"{BASE_URL}/docs", timeout=10)
        if response.status_code == 200:
            print(f"\n✓ Status Code: {response.status_code}")
            print(f"✓ Swagger UI is accessible")
            results.append(("GET /docs", True))
        else:
            print(f"\n✗ Status Code: {response.status_code}")
            results.append(("GET /docs", False))
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        results.append(("GET /docs", False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for endpoint, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} - {endpoint}")
    
    print(f"\n{'='*60}")
    print(f"Total: {passed}/{total} tests passed ({passed*100//total}%)")
    print(f"{'='*60}\n")
    
    if passed == total:
        print("🎉 All tests passed!")
    else:
        print("⚠️  Some tests failed. Check the server logs.")
    
    print(f"\n📖 API Documentation:")
    print(f"   • Swagger UI: {BASE_URL}/docs")
    print(f"   • ReDoc: {BASE_URL}/redoc\n")

if __name__ == "__main__":
    main()

