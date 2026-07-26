from homeassistant import config_entries
from homeassistant.const import CONF_ENTITY_ID
from homeassistant.helpers.selector import EntitySelector, EntitySelectorConfig # type: ignore
import voluptuous as vol


class WeatherLLMConfigFlow(config_entries.ConfigFlow, domain="weather_llm"):
    """Config flow for Weather LLM."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, str] | None = None):
        """Handle the initial setup."""
        if user_input is not None:
            return self.async_create_entry(
                title="Weather LLM",
                data={CONF_ENTITY_ID: user_input[CONF_ENTITY_ID]},
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_ENTITY_ID): EntitySelector(
                        EntitySelectorConfig(domain="weather")
                    )
                }
            ),
        )