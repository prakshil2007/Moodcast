🌤️ MoodCast
Weather-Based Mood & Activity Suggester
Product Requirements Document  |  Version 1.0  |  Hackathon Edition

### 1. Product Overview
MoodCast is a beginner-friendly web application that takes a user's city as input, fetches live weather data, and responds with personalized activity suggestions, food recommendations, and mood-matching content — all tailored to the current weather conditions.

It is designed as a hackathon project for beginner developers with intermediate Python skills, achievable in 24 hours using Flask, a free weather API, and basic HTML/CSS.

### 2. Problem Statement
**Problem:** People don't know what to do with their day based on the weather.
**User Pain:** Opening a weather app tells you the temperature but not what to do with it.
**Gap:** No simple tool connects live weather to personalized, mood-aware suggestions.
**Opportunity:** Build a fun, lightweight app that bridges weather data and lifestyle decisions.

### 3. Goals & Success Metrics
**3.1 Goals**
• Fetch live weather for any city using a free API
• Map weather conditions to mood categories and activity suggestions
• Display results in a visually engaging, color-coded UI
• Deliver a working demo in under 24 hours

**3.2 Success Metrics**
• Time to first working demo: < 8 hours
• Lines of Python code: 50 – 100
• API response time: < 2 seconds
• Weather conditions handled: At least 5 (sunny, rainy, cloudy, snowy, windy)

### 4. Target Users
• **Casual user**: Quick, fun activity suggestion
• **Student / beginner dev**: Clear, simple codebase to learn from
• **Hackathon judge**: Clean demo, clear value proposition

### 5. Features
**5.1 Core Features (MVP)**
• City Input: Text box where user types their city name (P0)
• Weather Fetch: Call OpenWeatherMap API and retrieve current conditions (P0)
• Mood Mapping: Map weather to mood (e.g. Rainy → Cozy, Sunny → Energetic) (P0)
• Activity Suggestion: Show 2–3 activity ideas based on mood (P0)
• Food Suggestion: Recommend food/drink to match the weather (P0)
• Color-coded UI: Background/theme color changes based on weather mood (P0)
• Weather Icon: Display emoji or icon representing current weather (P1)

### 6. Technical Stack
• **Backend**: Python + Flask
• **Weather Data**: OpenWeatherMap API (free tier)
• **Frontend**: HTML + CSS (Jinja2 templates)
• **HTTP Requests**: Python requests library

### 7. Weather → Mood Mapping Logic
| Weather Condition | Mood | Activity Ideas | Food Suggestion |
|-------------------|------|----------------|-----------------|
| Sunny ☀️ | Energetic | Go for a walk, visit a park, outdoor workout | Fresh salad or smoothie |
| Rainy 🌧️ | Cozy | Watch a movie, read a book, bake something | Hot soup or chai |
| Cloudy ⛅ | Calm | Journaling, light stretching, coffee shop visit | Sandwich or pasta |
| Snowy ❄️ | Magical | Build a snowman, hot cocoa at home, board games | Hot chocolate or stew |
| Windy 💨 | Restless | Fly a kite, listen to music, tidy your space | Spicy noodles or tea |
| Thunderstorm ⛈️ | Reflective | Watch a thriller, meditate, creative writing | Comfort food, grilled cheese |

### 8. User Flow
1. User opens the app in their browser
2. User types their city name in the input box and hits Submit
3. Flask backend calls OpenWeatherMap API with the city name
4. Backend maps the weather condition to a mood category
5. Results page renders with mood, activities, food suggestion, and themed colors
6. User can search again for a different city
