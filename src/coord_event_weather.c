#include "global.h"
#include "constants/weather.h"
#include "field_weather_util.h"
#include "coord_event_weather.h"

// Weather coord events are live in Reforged (Hoenn routes 113/119/120/123 use them,
// as in Emerald Legacy). The trigger is a COORD_EVENT_WEATHER_* id, which has its
// own numbering, so translate it to the WEATHER_* id the weather engine uses.
static const u8 sCoordWeatherMap[][2] = {
    {COORD_EVENT_WEATHER_SUNNY_CLOUDS,      WEATHER_SUNNY_CLOUDS},
    {COORD_EVENT_WEATHER_SUNNY,             WEATHER_SUNNY},
    {COORD_EVENT_WEATHER_RAIN,              WEATHER_RAIN},
    {COORD_EVENT_WEATHER_SNOW,              WEATHER_SNOW},
    {COORD_EVENT_WEATHER_RAIN_THUNDERSTORM, WEATHER_RAIN_THUNDERSTORM},
    {COORD_EVENT_WEATHER_FOG_HORIZONTAL,    WEATHER_FOG_HORIZONTAL},
    {COORD_EVENT_WEATHER_FOG_DIAGONAL,      WEATHER_FOG_DIAGONAL},
    {COORD_EVENT_WEATHER_VOLCANIC_ASH,      WEATHER_VOLCANIC_ASH},
    {COORD_EVENT_WEATHER_SANDSTORM,         WEATHER_SANDSTORM},
    {COORD_EVENT_WEATHER_SHADE,             WEATHER_SHADE},
    {COORD_EVENT_WEATHER_ROUTE119_CYCLE,    WEATHER_ROUTE119_CYCLE},
    {COORD_EVENT_WEATHER_ROUTE123_CYCLE,    WEATHER_ROUTE123_CYCLE},
};

void DoCoordEventWeather(u8 weatherId)
{
    u8 i;
    for (i = 0; i < NELEMS(sCoordWeatherMap); i++)
    {
        if (sCoordWeatherMap[i][0] == weatherId)
        {
            SetWeather(sCoordWeatherMap[i][1]);
            return;
        }
    }
}
