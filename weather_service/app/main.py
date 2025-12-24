"""
FastAPI Application for Weather Service
"""

from fastapi import FastAPI, HTTPException, Query, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional, List, Tuple
from pydantic import BaseModel, Field
from datetime import datetime
import os

from app.weather_service import WeatherService
from app.config import settings

# إنشاء تطبيق FastAPI
app = FastAPI(
    title="Weather Service API",
    description="خدمة API شاملة لجلب بيانات الطقس من OpenWeatherMap",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# إعداد CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# إنشاء instance من WeatherService
weather_service = WeatherService(
    api_key=settings.OPENWEATHER_API_KEY,
    default_language=settings.DEFAULT_LANGUAGE,
    default_units=settings.DEFAULT_UNITS
)


# ==================== Models ====================

class WeatherResponse(BaseModel):
    """نموذج استجابة بيانات الطقس"""
    success: bool
    data: dict
    timestamp: str


class ForecastResponse(BaseModel):
    """نموذج استجابة التوقعات"""
    success: bool
    data: List[dict]
    count: int
    timestamp: str


class PolygonWeatherResponse(BaseModel):
    """نموذج استجابة موحد لـ Polygon"""
    success: bool
    polygon: dict
    data: dict
    metadata: dict
    timestamp: str


class ErrorResponse(BaseModel):
    """نموذج استجابة الخطأ"""
    success: bool = False
    error: str
    timestamp: str


class PolygonRequest(BaseModel):
    """نموذج طلب Polygon"""
    coordinates: List[List[float]] = Field(
        ...,
        description="قائمة من الإحداثيات [[lat, lon], ...] - يجب أن يكون على الأقل 3 نقاط",
        min_items=3,
        example=[[16.0961, 44.9463], [16.0960, 44.9463], [16.0961, 44.9464], [16.0962, 44.9464]]
    )
    units: Optional[str] = Field(None, description="وحدة القياس (metric, imperial, kelvin)")
    language: Optional[str] = Field(None, description="اللغة (ar, en, etc.)")


class PolygonForecastRequest(PolygonRequest):
    """نموذج طلب توقعات Polygon"""
    limit: Optional[int] = Field(None, description="الحد الأقصى لعدد الفترات", ge=1, le=40)


class PolygonDailyForecastRequest(PolygonRequest):
    """نموذج طلب توقعات يومية Polygon"""
    days: int = Field(8, description="عدد الأيام", ge=1, le=8)


class PolygonDateTimeRequest(PolygonRequest):
    """نموذج طلب بيانات Polygon بعد وقت محدد"""
    datetime: str = Field(
        ...,
        description="التاريخ والوقت المطلوب (ISO format: YYYY-MM-DDTHH:MM:SS)",
        example="2025-12-22T12:00:00"
    )


# ==================== Endpoints ====================

@app.get("/", tags=["General"])
async def root():
    """ال endpoint الرئيسي"""
    return {
        "service": "Weather Service API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }


@app.get("/health", tags=["General"])
async def health_check():
    """فحص صحة الخدمة"""
    return {
        "status": "healthy",
        "service": "Weather Service",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/v1/weather/current", response_model=WeatherResponse, tags=["Weather"])
async def get_current_weather(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    units: Optional[str] = Query(None, description="وحدة القياس (metric, imperial, kelvin)"),
    language: Optional[str] = Query(None, description="اللغة (ar, en, etc.)")
):
    """
    الحصول على بيانات الطقس الحالي
    
    - **lat**: خط العرض (مطلوب)
    - **lon**: خط الطول (مطلوب)
    - **units**: وحدة القياس (metric, imperial, kelvin)
    - **language**: لغة الوصف
    """
    try:
        data = weather_service.get_current_weather_formatted(lat, lon, units, language)
        if not data:
            raise HTTPException(status_code=404, detail="لا يمكن جلب بيانات الطقس")
        
        return WeatherResponse(
            success=True,
            data=data,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/weather/current/raw", tags=["Weather"])
async def get_current_weather_raw(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    units: Optional[str] = Query(None, description="وحدة القياس"),
    language: Optional[str] = Query(None, description="اللغة")
):
    """الحصول على بيانات الطقس الحالي (خام)"""
    try:
        data = weather_service.get_current_weather(lat, lon, units, language)
        if not data:
            raise HTTPException(status_code=404, detail="لا يمكن جلب بيانات الطقس")
        
        return WeatherResponse(
            success=True,
            data=data,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/weather/forecast", response_model=ForecastResponse, tags=["Weather"])
async def get_forecast(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    units: Optional[str] = Query(None, description="وحدة القياس"),
    language: Optional[str] = Query(None, description="اللغة"),
    limit: Optional[int] = Query(None, description="الحد الأقصى لعدد الفترات", ge=1, le=40)
):
    """
    الحصول على توقعات الطقس لـ 5 أيام (كل 3 ساعات)
    """
    try:
        data = weather_service.get_forecast_formatted(lat, lon, units, language, limit)
        
        return ForecastResponse(
            success=True,
            data=data,
            count=len(data),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/weather/forecast/daily", response_model=ForecastResponse, tags=["Weather"])
async def get_daily_forecast(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    units: Optional[str] = Query(None, description="وحدة القياس"),
    language: Optional[str] = Query(None, description="اللغة"),
    days: int = Query(8, description="عدد الأيام", ge=1, le=8)
):
    """
    الحصول على التوقعات اليومية (حتى 8 أيام)
    """
    try:
        data = weather_service.get_daily_forecast(lat, lon, units, language, days)
        
        return ForecastResponse(
            success=True,
            data=data,
            count=len(data),
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/weather/summary", response_model=WeatherResponse, tags=["Weather"])
async def get_weather_summary(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180)
):
    """
    الحصول على ملخص شامل لبيانات الطقس (الحالي + توقعات)
    """
    try:
        data = weather_service.get_weather_summary(lat, lon)
        
        return WeatherResponse(
            success=True,
            data=data,
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/weather/map/tile", tags=["Maps"])
async def get_weather_map_tile(
    layer: str = Query(..., description="نوع الطبقة (clouds_new, precipitation_new, wind_new, temp_new, pressure_new)"),
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    zoom: int = Query(6, description="مستوى التكبير", ge=1, le=18)
):
    """
    الحصول على tile لخريطة الطقس (يتطلب معالجة إضافية للصور)
    """
    try:
        tile_data = weather_service.get_weather_map_tile(layer, lat, lon, zoom)
        if tile_data is None:
            raise HTTPException(status_code=404, detail="لا يمكن جلب خريطة الطقس")
        
        # تحويل numpy array إلى قائمة
        tile_list = tile_data.tolist()
        
        return {
            "success": True,
            "layer": layer,
            "lat": lat,
            "lon": lon,
            "zoom": zoom,
            "tile_shape": list(tile_data.shape),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/utils/latlon-to-tile", tags=["Utils"])
async def latlon_to_tile(
    lat: float = Query(..., description="خط العرض", ge=-90, le=90),
    lon: float = Query(..., description="خط الطول", ge=-180, le=180),
    zoom: int = Query(6, description="مستوى التكبير", ge=1, le=18)
):
    """تحويل إحداثيات lat/lon إلى tile coordinates"""
    try:
        x, y = weather_service.latlon_to_tile(lat, lon, zoom)
        return {
            "success": True,
            "lat": lat,
            "lon": lon,
            "zoom": zoom,
            "tile_x": x,
            "tile_y": y,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon/current", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon_current(
    request: PolygonRequest = Body(..., description="بيانات Polygon - الطقس الحالي")
):
    """
    الحصول على بيانات الطقس الحالي لمنطقة محددة بـ Polygon
    
    يتم حساب النقطة المركزية للمضلع وإرجاع بيانات الطقس الحالي لها.
    
    **صيغة الإحداثيات**: `[[lat, lon], [lat, lon], ...]`
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon(
            polygon_coords=polygon_coords,
            units=request.units,
            language=request.language
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data=result["weather"],
            metadata={
                "type": "current",
                "note": result.get("note", ""),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon/forecast", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon_forecast(
    request: PolygonForecastRequest = Body(..., description="بيانات Polygon - التوقعات (5 أيام)")
):
    """
    الحصول على توقعات الطقس (5 أيام كل 3 ساعات) لمنطقة محددة بـ Polygon
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon_forecast(
            polygon_coords=polygon_coords,
            units=request.units,
            language=request.language,
            limit=request.limit
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data={
                "forecast": result["forecast"],
                "count": result["count"]
            },
            metadata={
                "type": "forecast",
                "limit": request.limit,
                "note": result.get("note", ""),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon/forecast/daily", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon_daily(
    request: PolygonDailyForecastRequest = Body(..., description="بيانات Polygon - التوقعات اليومية (8 أيام)")
):
    """
    الحصول على التوقعات اليومية (حتى 8 أيام) لمنطقة محددة بـ Polygon
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon_daily(
            polygon_coords=polygon_coords,
            units=request.units,
            language=request.language,
            days=request.days
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data={
                "daily_forecast": result["daily_forecast"],
                "count": result["count"],
                "days": result["days"]
            },
            metadata={
                "type": "daily_forecast",
                "days": request.days,
                "note": result.get("note", ""),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon/summary", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon_summary(
    request: PolygonRequest = Body(..., description="بيانات Polygon - ملخص شامل")
):
    """
    الحصول على ملخص شامل لبيانات الطقس (الحالي + توقعات) لمنطقة محددة بـ Polygon
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon_summary(
            polygon_coords=polygon_coords,
            units=request.units,
            language=request.language
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data=result["summary"],
            metadata={
                "type": "summary",
                "note": result.get("note", ""),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon/at-datetime", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon_at_datetime(
    request: PolygonDateTimeRequest = Body(..., description="بيانات Polygon - الطقس في وقت محدد")
):
    """
    الحصول على بيانات الطقس لمنطقة محددة بـ Polygon في وقت محدد
    
    **ملاحظات مهمة**:
    - للبيانات **المستقبلية** (أقل من 5 أيام): سيتم البحث في التوقعات
    - للبيانات **التاريخية**: يتطلب اشتراك مدفوع في OpenWeather API
    
    **صيغة التاريخ**: `YYYY-MM-DDTHH:MM:SS` (ISO format)
    
    **أمثلة**:
    - `2025-12-22T12:00:00` - مستقبل (من التوقعات)
    - `2025-12-20T12:00:00` - تاريخ سابق (يتطلب اشتراك مدفوع)
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon_at_datetime(
            polygon_coords=polygon_coords,
            target_datetime=request.datetime,
            units=request.units,
            language=request.language
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data={
                "weather": result.get("weather"),
                "target_datetime": result.get("target_datetime"),
                "source": result.get("source"),
                "requested_at": result.get("requested_at")
            },
            metadata={
                "type": "datetime_specific",
                "target_datetime": request.datetime,
                "source": result.get("source", "unknown"),
                "note": result.get("note", ""),
                "error": result.get("error"),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/weather/polygon", response_model=PolygonWeatherResponse, tags=["Weather - Polygon"])
async def get_weather_for_polygon(
    request: PolygonRequest = Body(..., description="بيانات Polygon - الطقس الحالي (Legacy endpoint)")
):
    """
    [Legacy] الحصول على بيانات الطقس الحالي لمنطقة محددة بـ Polygon
    
    ⚠️ يرجى استخدام `/api/v1/weather/polygon/current` بدلاً منه
    """
    try:
        polygon_coords = [tuple(coord) for coord in request.coordinates]
        
        result = weather_service.get_weather_for_polygon(
            polygon_coords=polygon_coords,
            units=request.units,
            language=request.language
        )
        
        return PolygonWeatherResponse(
            success=True,
            polygon=result["polygon"],
            data=result["weather"],
            metadata={
                "type": "current",
                "note": result.get("note", ""),
                "units": request.units or "metric",
                "language": request.language or "ar"
            },
            timestamp=datetime.now().isoformat()
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# معالج الأخطاء العام
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            success=False,
            error=str(exc),
            timestamp=datetime.now().isoformat()
        ).dict()
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=4499)

