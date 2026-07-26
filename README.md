# Weather

A Home Assistant custom component that integrates your weather actions with Home Assistant's LLM (Large Language Model) tools. This allows your voice assistants and AI assistants to search weather forecasts.

## Requirements

- Home Assistant 2026.2.3 or later
- Weather devices to use with weather.get_forecasts

## Installation

### HACS (Recommended)

1. Open **HACS** in Home Assistant
2. Go to **Integrations**
3. Click the **⋯** (menu) button and select **Custom repositories**
4. Add this repository: `https://github.com/CalebBerhow/ha_weather_llm`
5. Search for **Weather LLM Assistant Tools**
6. Click **Install**
7. Restart Home Assistant

### Manual Installation

1. Clone this repository to your Home Assistant `custom_components` directory:
   ```bash
   git clone https://github.com/CalebBerhow/ha_weather_llm.git
   mv ha_weather_llm/custom_components/ha_weather_llm ~/.homeassistant/custom_components/
   ```
2. Restart Home Assistant

## Configuration

1. Go to **Settings** → **Devices & Services** → **Integrations**
2. Click **Create Integration** and search for **Weather LLM Assistant Tools**
3. Follow the setup wizard

## Troubleshooting

### Voice assistant not finding the tools
- Restart Home Assistant after installing this integration
- Verify that an LLM provider is configured in your Home Assistant and has the "Weather" API enabled.

## Development

### Prerequisites

You'll need Python 3.14.2, a virtual environment, and the project dependencies installed.

#### Windows

1. **Install Python 3.14.2**
   ```powershell
   # Download and install Python 3.14.2 from https://www.python.org/downloads/
   # Or use Windows Package Manager (winget)
   winget install Python.Python.3.14
   
   # Verify installation
   python --version
   ```

2. **Create virtual environment**
   ```powershell
   # Navigate to the project directory
   cd ha_mealie_llm
   
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```powershell
   # Upgrade pip
   python -m pip install --upgrade pip
   
   # Install requirements
   pip install -r requirements.txt
   ```

#### Linux (Ubuntu/Debian)

1. **Install Python 3.14.2**
   ```bash
   # Update package manager
   sudo apt-get update
   
   # Install Python 3.14.2
   sudo apt-get install python3.14
   
   # Verify installation
   python3 --version
   ```

2. **Create virtual environment**
   ```bash
   # Navigate to the project directory
   cd ha_mealie_llm
   
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   # Upgrade pip
   python -m pip install --upgrade pip
   
   # Install requirements
   pip install -r requirements.txt
   ```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Credits

- Built for [Home Assistant](https://www.home-assistant.io/)
- Integrates with [Mealie](https://mealie.io/)
- Author: [@CalebBerhow](https://github.com/CalebBerhow)
