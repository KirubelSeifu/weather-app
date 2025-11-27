# Weather App

A Python command-line weather application that fetches real-time weather data from OpenWeatherMap API.

## Features
- Get current weather for any city
- Temperature, humidity, and conditions display
- Error handling for network issues and invalid cities
- Secure API key management using environment variables

## Setup
1. Clone this repository
2. Install requirements: `pip install requests python-dotenv`
3. Get API key from [OpenWeatherMap](https://openweathermap.org/api)
4. Create `.env` file: `WEATHER_API_KEY=your_key_here`
5. Run: `python weather.py`

## Technologies
- Python 3
- Requests library
- OpenWeatherMap API