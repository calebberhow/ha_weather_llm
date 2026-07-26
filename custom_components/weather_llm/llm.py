from typing import cast

import voluptuous as vol

from homeassistant.const import CONF_ENTITY_ID
from homeassistant.core import HomeAssistant
from homeassistant.helpers import llm
from homeassistant.util import dt as dt_util
from homeassistant.util.json import JsonArrayType, JsonObjectType

DOMAIN = "weather_llm"


def _format_forecast_response(hass: HomeAssistant, entity_id: str, response: JsonObjectType) -> JsonObjectType:
    """Convert raw weather forecast payloads into LLM-friendly, timezone-aware data."""
    forecast_payload = response.get(entity_id)
    if not isinstance(forecast_payload, dict):
        return response
    forecasts = forecast_payload.get("forecast")
    if not isinstance(forecasts, list) or not forecasts:
        return response

    timezone = dt_util.get_time_zone(hass.config.time_zone) or dt_util.DEFAULT_TIME_ZONE
    local_tz_name = str(timezone) if timezone else "unknown"

    formatted_forecasts: JsonArrayType = []
    for item in forecasts:
        if not isinstance(item, dict):
            continue

        timestamp_raw = item.get("datetime")
        parsed_dt = dt_util.parse_datetime(timestamp_raw) if isinstance(timestamp_raw, str) else None
        local_dt = dt_util.as_local(parsed_dt) if parsed_dt else None

        formatted_item = dict(item)
        if "datetime" in formatted_item:
            formatted_item["datetime"] = local_dt.strftime("%Y-%m-%d %I:%M %p") if local_dt else timestamp_raw
            formatted_item["datetime_utc"] = timestamp_raw

        formatted_forecasts.append(formatted_item)

    return {
        "entity_id": entity_id,
        "timezone": local_tz_name,
        "forecast": formatted_forecasts,
    }


class WeatherForecastSearchTool(llm.Tool):
    """Tool for searching weather forecasts."""

    name = "get_weather_forecasts"

    description = (
        "Retrieve weather forecasts based on location and date. "
        "Use this when the user asks about the weather. "
        "If the user asks for 'forecast today' or 'forecast tomorrow' or similar, use the 'datetime' field to compare dates to the current date. "
        "If the current date is needed, use assist__GetDateTime to get the current date and time in UTC. "
        "Hourly forecasts will provide at least 48 hours of data without providing prior hours. Daily forecasts will provide at least 7 days of data, including the current day. "
    )

    parameters = vol.Schema(
        {
            vol.Required(
                "forecast_type",
                description="Type of the forecast to request. Must be either 'daily' or 'hourly'. Hourly forecasts will provide at least 48 hours of data without providing prior hours. Daily forecasts will provide at least 6 days of data, including the current day. Ensure the forecast_type is appropriate to provide data for the day(s) requested.",
            ): str,
        }
    )

    async def async_call(
        self,
        hass: HomeAssistant,
        tool_input: llm.ToolInput,
        llm_context: llm.LLMContext
    ) -> JsonObjectType:
        data = cast(dict[str, str], self.parameters(tool_input.tool_args))
        forecast_type = data["forecast_type"]

        entries = hass.config_entries.async_entries(DOMAIN)

        if not entries:
            return {
                "error": "Weather LLM is not configured"
            }

        entity_id = entries[0].data.get(CONF_ENTITY_ID)

        if not entity_id:
            return {
                "error": "No weather target configured"
            }

        response = await hass.services.async_call(
            "weather",
            "get_forecasts",
            service_data={
                "type": forecast_type,
            },
            target={
                CONF_ENTITY_ID: entity_id
            },
            blocking=True,
            return_response=True,
        )

        if response is None:
            return {"error": "Weather integration returned no response"}

        return _format_forecast_response(hass, entity_id, response)

class WeatherLLMAPI(llm.API):
    """Expose Weather tools to Assist."""

    id = DOMAIN

    async def async_get_api_instance(
        self,
        llm_context: llm.LLMContext
    ) -> llm.APIInstance:
        return llm.APIInstance(
            self, 
            "Always use these tools to search for weather forecast information.", 
            llm_context, 
            [
                WeatherForecastSearchTool()
            ]
        )

async def async_setup_llm(hass: HomeAssistant):
    """Register the Weather LLM API with Home Assistant."""
    if any(api.id == DOMAIN for api in llm.async_get_apis(hass)):
        return

    api = WeatherLLMAPI(hass=hass, id=DOMAIN, name="Weather")

    llm.async_register_api(
        hass,
        api,
    )