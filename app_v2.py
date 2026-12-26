from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Fetch the API key from environment variables (make sure it's in your .env file)
API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")

# Our weather-to-mood mapping logic based on PRD
weather_mood_map = {
    "Clear": {"mood": "Energetic", "activities": ["Go for a walk", "Visit a park", "Outdoor workout"], "food": "Fresh salad or smoothie", "color": "#fcd34d", "icon": "☀️"},
    "Rain": {"mood": "Cozy", "activities": ["Watch a movie", "Read a book", "Bake something"], "food": "Hot soup or chai", "color": "#9ca3af", "icon": "🌧️"},
    "Drizzle": {"mood": "Cozy", "activities": ["Watch a movie", "Read a book", "Bake something"], "food": "Hot soup or chai", "color": "#9ca3af", "icon": "🌧️"},
    "Clouds": {"mood": "Calm", "activities": ["Journaling", "Light stretching", "Coffee shop visit"], "food": "Sandwich or pasta", "color": "#cbd5e1", "icon": "⛅"},
    "Snow": {"mood": "Magical", "activities": ["Build a snowman", "Hot cocoa at home", "Board games"], "food": "Hot chocolate or stew", "color": "#f1f5f9", "icon": "❄️"},
    "Thunderstorm": {"mood": "Reflective", "activities": ["Watch a thriller", "Meditate", "Creative writing"], "food": "Comfort food, grilled cheese", "color": "#374151", "icon": "⛈️"},
    # We will map standard Atmosphere conditions (Mist, Fog, Haze, Dust) to "Windy/Restless" based on the vibes in the PRD, as raw "Windy" is a speed, not condition.
    "Mist": {"mood": "Restless", "activities": ["Fly a kite", "Listen to music", "Tidy your space"], "food": "Spicy noodles or tea", "color": "#a7f3d0", "icon": "💨"},
    "Haze": {"mood": "Restless", "activities": ["Fly a kite", "Listen to music", "Tidy your space"], "food": "Spicy noodles or tea", "color": "#a7f3d0", "icon": "💨"},
}

def get_mapping(weather_main):
    """Fallback to Clouds mapping if the weather condition isn't defined explicitly."""
    return weather_mood_map.get(weather_main, weather_mood_map["Clouds"])

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form.get("city")
        if not city:
            return render_template("index_v2.html", error="Please enter a city name.")
        
        if not API_KEY or API_KEY == "your_api_key_here":
            return render_template("index_v2.html", error="API Key is missing! Please add it to your .env file.")

        # API Call to OpenWeatherMap
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        
        try:
            response = requests.get(url)
            
            if response.status_code == 200:
                data = response.json()
                weather_main = data['weather'][0]['main']
                temp = round(data['main']['temp'])
                description = data['weather'][0]['description'].capitalize()
                
                # Fetch mapped mood, activities, and colors
                mapping = get_mapping(weather_main)
                
                return render_template("result_v2.html", 
                                       city=data["name"], 
                                       temp=temp,
                                       desc=description,
                                       mapping=mapping,
                                       weather_main=weather_main)
            else:
                error_data = response.json()
                api_message = error_data.get('message', 'Unknown error').capitalize()
                
                # Check for specific API Key error (brand new keys take time to activate)
                if response.status_code == 401:
                    error_msg = f"API Key Error: {api_message}. (Note: New OpenWeatherMap keys often take 30 mins to 2 hours to activate!)"
                # Check for standard 404 not found
                elif response.status_code == 404:
                    error_msg = "City not found. Please double-check the spelling!"
                else:
                    error_msg = f"API Error {response.status_code}: {api_message}"
                    
                return render_template("index_v2.html", error=error_msg)
        except Exception as e:
            return render_template("index_v2.html", error=f"An error occurred: {str(e)}")

    return render_template("index_v2.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
