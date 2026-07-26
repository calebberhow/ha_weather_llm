from typing import cast

import voluptuous as vol

from homeassistant.const import CONF_ENTITY_ID
from homeassistant.core import HomeAssistant
from homeassistant.helpers import llm
from homeassistant.util.json import JsonObjectType

DOMAIN = "weather_llm"

class WeatherForecastSearchTool(llm.Tool):
    """Tool for searching weather forecasts."""

    name = "search_weather_forecasts"

    description = (
        "Search for weather forecasts based on location and date. "
        "Use this when the user asks about the weather. "
        "Returns a short list of weather forecasts matching the search criteria."
    )

    parameters = vol.Schema(
        {
            vol.Required(
                "forecast_type",
                description="Type of the forecast to request. Must be either 'daily' or 'hourly'.",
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

        return response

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