from __future__ import annotations

import voluptuous as vol
from homeassistant.helpers import selector
from homeassistant import config_entries
from homeassistant.core import HomeAssistant

from .const import DOMAIN, DEFAULT_PERSISTENCE_CHECK_INTERVAL_MINUTES


class ClimateManagerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input: dict | None = None):
        # Only allow a single entry
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")

        if user_input is not None:
            return self.async_create_entry(title="Climate Manager", data={})

        # No options to configure — empty form confirms creation
        return self.async_show_form(step_id="user", data_schema=vol.Schema({}))

    @staticmethod
    def async_get_options_flow(config_entry):
        return ClimateManagerOptionsFlow()

    async def async_step_import(self, user_input: dict | None = None):
        # Support YAML import for backward compatibility
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")
        return self.async_create_entry(title="Climate Manager", data={})


class ClimateManagerOptionsFlow(config_entries.OptionsFlow):
    """Handle Climate Manager integration options."""

    async def async_step_init(self, user_input: dict | None = None):
        """Manage temperature persistence options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        current_interval = self.config_entry.options.get(
            "temperature_persistence_interval",
            DEFAULT_PERSISTENCE_CHECK_INTERVAL_MINUTES,
        )
        schema = vol.Schema({
            vol.Required(
                "temperature_persistence_interval",
                default=current_interval,
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(
                    min=1,
                    max=60,
                    step=1,
                    mode=selector.NumberSelectorMode.BOX,
                )
            ),
        })
        return self.async_show_form(step_id="init", data_schema=schema)
