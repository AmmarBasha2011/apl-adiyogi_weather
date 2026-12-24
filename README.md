# مكتبة adiyogi_weather للغة APL

مكتبة adiyogi_weather للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adiyogi_weather`.

## التثبيت

```
عمار مكتبة تحميل adiyogi_weather
```

أو من داخل مشروعك:

```apl
استورد adiyogi_weather
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adiyogi_weather`، فلازم تكون متسطبة:

```
pip install adiyogi-weather
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 54، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اد_يوجي_ويذر_سيرفيسيس_أساس_أساس_سيرفيك` | `adiyogi_weather.services.base.BaseService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك` | `adiyogi_weather.services.geocoding.GeocodingService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_سيرتش` | `adiyogi_weather.services.geocoding.GeocodingService.search` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_سيرتش_اسينك` | `adiyogi_weather.services.geocoding.GeocodingService.search_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك` | `adiyogi_weather.services.solar.SolarService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.solar.SolarService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.solar.SolarService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك` | `adiyogi_weather.services.seasonal.SeasonalService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.seasonal.SeasonalService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.seasonal.SeasonalService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك` | `adiyogi_weather.services.flood.FloodService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.flood.FloodService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.flood.FloodService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك` | `adiyogi_weather.services.climate.ClimateService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_بروجيكتيونس` | `adiyogi_weather.services.climate.ClimateService.get_projections` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_بروجيكتيونس_اسينك` | `adiyogi_weather.services.climate.ClimateService.get_projections_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_سوماري` | `adiyogi_weather.services.climate.ClimateService.get_summary` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك` | `adiyogi_weather.services.marine.MarineService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.marine.MarineService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_كورينت` | `adiyogi_weather.services.marine.MarineService.get_current` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_كورينت_اسينك` | `adiyogi_weather.services.marine.MarineService.get_current_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك` | `adiyogi_weather.services.historical_forecast.HistoricalForecastService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.historical_forecast.HistoricalForecastService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.historical_forecast.HistoricalForecastService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك` | `adiyogi_weather.services.historical.HistoricalService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_جلب_ويثير` | `adiyogi_weather.services.historical.HistoricalService.get_weather` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_جلب_ويثير_اسينك` | `adiyogi_weather.services.historical.HistoricalService.get_weather_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك` | `adiyogi_weather.services.weather.WeatherService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.weather.WeatherService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.weather.WeatherService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_كورينت` | `adiyogi_weather.services.weather.WeatherService.get_current` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_كورينت_اسينك` | `adiyogi_weather.services.weather.WeatherService.get_current_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك` | `adiyogi_weather.services.air_quality.AirQualityService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.air_quality.AirQualityService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.air_quality.AirQualityService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_كورينت` | `adiyogi_weather.services.air_quality.AirQualityService.get_current` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_كورينت_اسينك` | `adiyogi_weather.services.air_quality.AirQualityService.get_current_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_هيستوريكال` | `adiyogi_weather.services.air_quality.AirQualityService.get_historical` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_هيستوريكال_اسينك` | `adiyogi_weather.services.air_quality.AirQualityService.get_historical_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك` | `adiyogi_weather.services.elevation.ElevationService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_جلب_بوينت` | `adiyogi_weather.services.elevation.ElevationService.get_point` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_جلب_بوينت_اسينك` | `adiyogi_weather.services.elevation.ElevationService.get_point_async` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك` | `adiyogi_weather.services.ensemble.EnsembleService` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_جلب_فوريكاست` | `adiyogi_weather.services.ensemble.EnsembleService.get_forecast` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_جلب_فوريكاست_اسينك` | `adiyogi_weather.services.ensemble.EnsembleService.get_forecast_async` | دالة |
| `اد_يوجي_ويذر_كلينت_ويثير_SDK` | `adiyogi_weather.client.WeatherSDK` | دالة |
| `اد_يوجي_ويذر_كلينت_ويثير_SDK_أغلق` | `adiyogi_weather.client.WeatherSDK.close` | دالة |
| `اد_يوجي_ويذر_كلينت_ويثير_SDK_اكلوس` | `adiyogi_weather.client.WeatherSDK.aclose` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_API_خطأ` | `adiyogi_weather.exceptions.APIError` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_كونفيجوراتيون_خطأ` | `adiyogi_weather.exceptions.ConfigurationError` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_معدل_حد_خطأ` | `adiyogi_weather.exceptions.RateLimitError` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_نيتورك_خطأ` | `adiyogi_weather.exceptions.NetworkError` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_ويثير_SDK_خطأ` | `adiyogi_weather.exceptions.WeatherSDKError` | دالة |
| `اد_يوجي_ويذر_يكسيبتيونس_ينفاليد_كورديناتيس_خطأ` | `adiyogi_weather.exceptions.InvalidCoordinatesError` | دالة |
| `اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_BASE_URL` | `adiyogi_weather.services.geocoding.GeocodingService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_BASE_URL` | `adiyogi_weather.services.solar.SolarService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_BASE_URL` | `adiyogi_weather.services.seasonal.SeasonalService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_BASE_URL` | `adiyogi_weather.services.flood.FloodService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_BASE_URL` | `adiyogi_weather.services.climate.ClimateService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_BASE_URL` | `adiyogi_weather.services.marine.MarineService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_BASE_URL` | `adiyogi_weather.services.historical_forecast.HistoricalForecastService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_BASE_URL` | `adiyogi_weather.services.historical.HistoricalService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_BASE_URL` | `adiyogi_weather.services.weather.WeatherService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_BASE_URL` | `adiyogi_weather.services.air_quality.AirQualityService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_BASE_URL` | `adiyogi_weather.services.elevation.ElevationService.BASE_URL` | ثابت |
| `اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_BASE_URL` | `adiyogi_weather.services.ensemble.EnsembleService.BASE_URL` | ثابت |
