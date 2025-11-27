import os
import requests
from dotenv import load_dotenv

load_dotenv()
def get_weather(city,api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    try:
        params = {
            'q': city,
            'appid': api_key,
            'units': 'metric'
        }
        response = requests.get(base_url, params=params)
        
        if response.status_code ==200:
            data =response.json()
            display_weather(data)
        else:
            print(f"Error: City Not Found Or API Issue. Status Code: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("Error: No Internet Connection")
    except Exception as e:
        print(f"An Unexpected Error Occurred: {e}") 


def display_weather(data):
    city = data['name']
    country = data['sys']['country']
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity']
    pressure = data['main']['pressure']
    wind_speed = data['wind']['speed']
    weather_desc = data['weather'][0]['description'].title()
    
    print(f"\n---Weather In {city},{country}---")
    print(f"Temperature: {temp}°C")
    print(f"Feels Like: {feels_like}°C")
    print(f"Humidity: {humidity}%")
    print(f"Pressure: {pressure}")
    print(f"Wind Speed: {wind_speed}")
    print(f"Condition: {weather_desc}")
       
def main():
    API_KEY =  os.getenv('WEATHER_API_KEY')
    
    if not API_KEY:
        print("Error: Please Create A .env File With WEATHER_API_KEY = your_key")
        return
    
    recent_cities = []
    
    
    while True:
        print("\n--- Weather App ---")
        print("1. Check Weather")
        print("2. Show Recent Cities")
        print("3. Exit")
        
        choice = int(input("Enter Your Choice: "))
        
        if choice == 1:
            city = input("Enter The City: ")
            get_weather(city, API_KEY)
            if city not in recent_cities:
                recent_cities.append(city)
                if len(recent_cities) > 5:
                    recent_cities.pop(0)
        elif choice == 2:
            print("--- Recent Cities ---")
            for i, city_name in enumerate(recent_cities,1):
                print(f"{i}.{city_name}")
        elif choice == 3:
            print("Good Bye!")
            break
        else:
            print("Invalid Choice!")
         
        
if __name__ =="__main__":
      main()          