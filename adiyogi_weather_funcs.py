"""مولّد تلقائياً — مكتبة adiyogi_weather لـ APL.

مكتبة adiyogi_weather للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adiyogi_weather، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADIYOGI_WEATHER_FUNCS = {
    "اد_يوجي_ويذر_سيرفيسيس_أساس_أساس_سيرفيك": "adiyogi_weather.services.base.BaseService",
    "اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك": "adiyogi_weather.services.geocoding.GeocodingService",
    "اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_سيرتش": "adiyogi_weather.services.geocoding.GeocodingService.search",
    "اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_سيرتش_اسينك": "adiyogi_weather.services.geocoding.GeocodingService.search_async",
    "اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك": "adiyogi_weather.services.solar.SolarService",
    "اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.solar.SolarService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.solar.SolarService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك": "adiyogi_weather.services.seasonal.SeasonalService",
    "اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.seasonal.SeasonalService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.seasonal.SeasonalService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك": "adiyogi_weather.services.flood.FloodService",
    "اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.flood.FloodService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.flood.FloodService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك": "adiyogi_weather.services.climate.ClimateService",
    "اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_بروجيكتيونس": "adiyogi_weather.services.climate.ClimateService.get_projections",
    "اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_بروجيكتيونس_اسينك": "adiyogi_weather.services.climate.ClimateService.get_projections_async",
    "اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_جلب_سوماري": "adiyogi_weather.services.climate.ClimateService.get_summary",
    "اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك": "adiyogi_weather.services.marine.MarineService",
    "اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.marine.MarineService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_كورينت": "adiyogi_weather.services.marine.MarineService.get_current",
    "اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_جلب_كورينت_اسينك": "adiyogi_weather.services.marine.MarineService.get_current_async",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك": "adiyogi_weather.services.historical_forecast.HistoricalForecastService",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.historical_forecast.HistoricalForecastService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.historical_forecast.HistoricalForecastService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك": "adiyogi_weather.services.historical.HistoricalService",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_جلب_ويثير": "adiyogi_weather.services.historical.HistoricalService.get_weather",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_جلب_ويثير_اسينك": "adiyogi_weather.services.historical.HistoricalService.get_weather_async",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك": "adiyogi_weather.services.weather.WeatherService",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.weather.WeatherService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.weather.WeatherService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_كورينت": "adiyogi_weather.services.weather.WeatherService.get_current",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_جلب_كورينت_اسينك": "adiyogi_weather.services.weather.WeatherService.get_current_async",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك": "adiyogi_weather.services.air_quality.AirQualityService",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.air_quality.AirQualityService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.air_quality.AirQualityService.get_forecast_async",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_كورينت": "adiyogi_weather.services.air_quality.AirQualityService.get_current",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_كورينت_اسينك": "adiyogi_weather.services.air_quality.AirQualityService.get_current_async",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_هيستوريكال": "adiyogi_weather.services.air_quality.AirQualityService.get_historical",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_جلب_هيستوريكال_اسينك": "adiyogi_weather.services.air_quality.AirQualityService.get_historical_async",
    "اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك": "adiyogi_weather.services.elevation.ElevationService",
    "اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_جلب_بوينت": "adiyogi_weather.services.elevation.ElevationService.get_point",
    "اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_جلب_بوينت_اسينك": "adiyogi_weather.services.elevation.ElevationService.get_point_async",
    "اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك": "adiyogi_weather.services.ensemble.EnsembleService",
    "اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_جلب_فوريكاست": "adiyogi_weather.services.ensemble.EnsembleService.get_forecast",
    "اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_جلب_فوريكاست_اسينك": "adiyogi_weather.services.ensemble.EnsembleService.get_forecast_async",
    "اد_يوجي_ويذر_كلينت_ويثير_SDK": "adiyogi_weather.client.WeatherSDK",
    "اد_يوجي_ويذر_كلينت_ويثير_SDK_أغلق": "adiyogi_weather.client.WeatherSDK.close",
    "اد_يوجي_ويذر_كلينت_ويثير_SDK_اكلوس": "adiyogi_weather.client.WeatherSDK.aclose",
    "اد_يوجي_ويذر_يكسيبتيونس_API_خطأ": "adiyogi_weather.exceptions.APIError",
    "اد_يوجي_ويذر_يكسيبتيونس_كونفيجوراتيون_خطأ": "adiyogi_weather.exceptions.ConfigurationError",
    "اد_يوجي_ويذر_يكسيبتيونس_معدل_حد_خطأ": "adiyogi_weather.exceptions.RateLimitError",
    "اد_يوجي_ويذر_يكسيبتيونس_نيتورك_خطأ": "adiyogi_weather.exceptions.NetworkError",
    "اد_يوجي_ويذر_يكسيبتيونس_ويثير_SDK_خطأ": "adiyogi_weather.exceptions.WeatherSDKError",
    "اد_يوجي_ويذر_يكسيبتيونس_ينفاليد_كورديناتيس_خطأ": "adiyogi_weather.exceptions.InvalidCoordinatesError",
}

ADIYOGI_WEATHER_CONSTS = {
    "اد_يوجي_ويذر_سيرفيسيس_جيوكودينج_جيوكودينج_سيرفيك_BASE_URL": "adiyogi_weather.services.geocoding.GeocodingService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_سولار_سولار_سيرفيك_BASE_URL": "adiyogi_weather.services.solar.SolarService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_سيسونال_سيسونال_سيرفيك_BASE_URL": "adiyogi_weather.services.seasonal.SeasonalService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_فلود_فلود_سيرفيك_BASE_URL": "adiyogi_weather.services.flood.FloodService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_كليمات_كليمات_سيرفيك_BASE_URL": "adiyogi_weather.services.climate.ClimateService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_مارين_مارين_سيرفيك_BASE_URL": "adiyogi_weather.services.marine.MarineService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_فوريكاست_هيستوريكال_فوريكاست_سيرفيك_BASE_URL": "adiyogi_weather.services.historical_forecast.HistoricalForecastService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_هيستوريكال_هيستوريكال_سيرفيك_BASE_URL": "adiyogi_weather.services.historical.HistoricalService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_ويثير_ويثير_سيرفيك_BASE_URL": "adiyogi_weather.services.weather.WeatherService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_ير_كواليتي_ير_كواليتي_سيرفيك_BASE_URL": "adiyogi_weather.services.air_quality.AirQualityService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_يليفاتيون_يليفاتيون_سيرفيك_BASE_URL": "adiyogi_weather.services.elevation.ElevationService.BASE_URL",
    "اد_يوجي_ويذر_سيرفيسيس_ينسيمبل_ينسيمبل_سيرفيك_BASE_URL": "adiyogi_weather.services.ensemble.EnsembleService.BASE_URL",
}

IMPORT_MODULES = ['adiyogi_weather', 'adiyogi_weather.client', 'adiyogi_weather.exceptions', 'adiyogi_weather.services.air_quality', 'adiyogi_weather.services.base', 'adiyogi_weather.services.climate', 'adiyogi_weather.services.elevation', 'adiyogi_weather.services.ensemble', 'adiyogi_weather.services.flood', 'adiyogi_weather.services.geocoding', 'adiyogi_weather.services.historical', 'adiyogi_weather.services.historical_forecast', 'adiyogi_weather.services.marine', 'adiyogi_weather.services.seasonal', 'adiyogi_weather.services.solar', 'adiyogi_weather.services.weather']
IMPORT_CHECK = r"(?<![\w.])(?:adiyogi_weather)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADIYOGI_WEATHER_HELP = [
    "# adiyogi_weather - مكتبة adiyogi_weather للغة APL",
]

_ADIYOGI_WEATHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adiyogi_weather_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADIYOGI_WEATHER_CONSTS:
        return ADIYOGI_WEATHER_CONSTS[word]
    if word in ADIYOGI_WEATHER_FUNCS:
        return ADIYOGI_WEATHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADIYOGI_WEATHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADIYOGI_WEATHER_TOKEN.sub(_adiyogi_weather_replace, text)
