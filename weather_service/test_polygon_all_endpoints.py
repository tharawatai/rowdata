"""
سكريبت لاختبار جميع Polygon endpoints
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:4499"

# مثال على polygon (إحداثيات منطقة)
polygon_coords = [
    [16.0961, 44.9463],
    [16.0960, 44.9463],
    [16.0961, 44.9464],
    [16.0962, 44.9464]
]

def print_section(title):
    """طباعة عنوان قسم"""
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)

def test_polygon_current():
    """اختبار الطقس الحالي"""
    print_section("1. POST /api/v1/weather/polygon/current")
    
    payload = {
        "coordinates": polygon_coords,
        "language": "ar",
        "units": "metric"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/current", json=payload, timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Success: {data['success']}")
            print(f"✓ Polygon Center: lat={data['polygon']['center']['lat']}, lon={data['polygon']['center']['lon']}")
            
            if 'temperature' in data['data']:
                temp = data['data']['temperature']
                print(f"✓ Temperature: {temp['current']}°C")
            
            print(f"\nFull Response:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_polygon_forecast():
    """اختبار التوقعات"""
    print_section("2. POST /api/v1/weather/polygon/forecast")
    
    payload = {
        "coordinates": polygon_coords,
        "language": "ar",
        "units": "metric",
        "limit": 5
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/forecast", json=payload, timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Success: {data['success']}")
            print(f"✓ Forecast Count: {data['data']['count']}")
            print(f"✓ Metadata Type: {data['metadata']['type']}")
            
            if data['data']['forecast']:
                first = data['data']['forecast'][0]
                print(f"✓ First Forecast: {first.get('datetime')} - {first['temperature']['current']}°C")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_polygon_daily():
    """اختبار التوقعات اليومية"""
    print_section("3. POST /api/v1/weather/polygon/forecast/daily")
    
    payload = {
        "coordinates": polygon_coords,
        "language": "ar",
        "units": "metric",
        "days": 3
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/forecast/daily", json=payload, timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Success: {data['success']}")
            print(f"✓ Daily Count: {data['data']['count']}")
            print(f"✓ Days: {data['data']['days']}")
            
            if data['data']['daily_forecast']:
                first = data['data']['daily_forecast'][0]
                print(f"✓ First Day: {first.get('date')}")
                print(f"  Min: {first['temperature']['min']}°C, Max: {first['temperature']['max']}°C")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_polygon_summary():
    """اختبار الملخص الشامل"""
    print_section("4. POST /api/v1/weather/polygon/summary")
    
    payload = {
        "coordinates": polygon_coords,
        "language": "ar",
        "units": "metric"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/summary", json=payload, timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Success: {data['success']}")
            print(f"✓ Metadata Type: {data['metadata']['type']}")
            
            if 'current' in data['data']['summary']:
                print(f"✓ Has Current Weather: Yes")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_polygon_at_datetime():
    """اختبار الطقس في وقت محدد"""
    print_section("5. POST /api/v1/weather/polygon/at-datetime")
    
    # تاريخ مستقبلي (من التوقعات)
    future_dt = (datetime.now() + timedelta(hours=12)).strftime("%Y-%m-%dT%H:00:00")
    
    payload = {
        "coordinates": polygon_coords,
        "datetime": future_dt,
        "language": "ar",
        "units": "metric"
    }
    
    print(f"Target DateTime: {future_dt} (مستقبلي - من التوقعات)")
    
    try:
        response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/at-datetime", json=payload, timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Success: {data['success']}")
            print(f"✓ Source: {data['metadata']['source']}")
            print(f"✓ Target DateTime: {data['data']['target_datetime']}")
            
            if data['data']['weather']:
                weather = data['data']['weather']
                if 'temperature' in weather:
                    print(f"✓ Temperature: {weather['temperature']['current']}°C")
                if 'datetime' in weather:
                    print(f"✓ Forecast DateTime: {weather['datetime']}")
            
            return True
        else:
            print(f"✗ Error: {response.status_code}")
            print(response.text)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def main():
    """اختبار جميع endpoints"""
    print("\n" + "=" * 80)
    print("Polygon Weather Endpoints - Comprehensive Test")
    print("=" * 80)
    print(f"\nPolygon Coordinates ({len(polygon_coords)} points):")
    for i, coord in enumerate(polygon_coords):
        print(f"  [{i+1}] lat={coord[0]}, lon={coord[1]}")
    
    results = []
    
    results.append(("Current", test_polygon_current()))
    results.append(("Forecast", test_polygon_forecast()))
    results.append(("Daily Forecast", test_polygon_daily()))
    results.append(("Summary", test_polygon_summary()))
    results.append(("At DateTime", test_polygon_at_datetime()))
    
    # Summary
    print_section("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} - {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed ({passed*100//total}%)")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()


