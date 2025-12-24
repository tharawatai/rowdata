"""
سكريبت لاختبار endpoint Polygon
"""

import requests
import json

BASE_URL = "http://localhost:4499"

# مثال على polygon (إحداثيات منطقة)
polygon_coords = [
    [16.0961, 44.9463],  # [lat, lon]
    [16.0960, 44.9463],
    [16.0961, 44.9464],
    [16.0962, 44.9464],
    [16.0961, 44.9463]  # إغلاق المضلع (اختياري)
]

def test_polygon_endpoint():
    """اختبار endpoint Polygon"""
    print("=" * 80)
    print("اختبار GET /api/v1/weather/polygon")
    print("=" * 80)
    
    url = f"{BASE_URL}/api/v1/weather/polygon"
    
    payload = {
        "coordinates": polygon_coords,
        "language": "ar",
        "units": "metric"
    }
    
    print(f"\n📍 Polygon Coordinates ({len(polygon_coords)} points):")
    for i, coord in enumerate(polygon_coords):
        print(f"  [{i+1}] lat={coord[0]}, lon={coord[1]}")
    
    print(f"\n🌐 URL: POST {url}")
    print(f"\n📤 Request Body:")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        
        print(f"\n📥 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            print(f"\n✅ Response:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
            
            if data.get('success'):
                result_data = data.get('data', {})
                
                # معلومات Polygon
                if 'polygon' in result_data:
                    polygon_info = result_data['polygon']
                    print(f"\n📐 Polygon Info:")
                    print(f"  - Center: lat={polygon_info['center']['lat']}, lon={polygon_info['center']['lon']}")
                    print(f"  - Points Count: {polygon_info['points_count']}")
                
                # بيانات الطقس
                if 'weather' in result_data:
                    weather = result_data['weather']
                    if 'temperature' in weather:
                        temp = weather['temperature']
                        print(f"\n🌡️  Weather:")
                        print(f"  - Temperature: {temp.get('current')}°C")
                        print(f"  - Feels like: {temp.get('feels_like')}°C")
                    
                    if 'weather' in weather:
                        w = weather['weather']
                        print(f"  - Description: {w.get('description')}")
                    
                    if 'humidity' in weather:
                        print(f"  - Humidity: {weather['humidity']}%")
            
            return data
        else:
            print(f"\n❌ Error: {response.status_code}")
            try:
                error_data = response.json()
                print(f"Error Details: {json.dumps(error_data, indent=2, ensure_ascii=False)}")
            except:
                print(f"Response: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Error: Cannot connect to server. Is it running?")
        return None
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return None

if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("Polygon Weather Endpoint Test")
    print("=" * 80)
    
    result = test_polygon_endpoint()
    
    print("\n" + "=" * 80)
    print("Test completed")
    print("=" * 80 + "\n")


