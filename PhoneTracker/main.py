import phonenumbers
from phonenumbers import geocoder, carrier, timezone
from opencage.geocoder import OpenCageGeocode
import folium
from datetime import datetime
import pytz

# Phone number in E.164 format
number = "+44 20 7946 0958"  # Replace with the number you want to analyze

# Parse number
pepnumber = phonenumbers.parse(number)
location = geocoder.description_for_number(pepnumber, "en")
service_pro = carrier.name_for_number(pepnumber, "en")
time_zones = timezone.time_zones_for_number(pepnumber)
country_code = pepnumber.country_code
national_number = pepnumber.national_number
line_type = phonenumbers.number_type(pepnumber)

# Local time in first timezone found
local_time = "Unknown"
if time_zones:
    tz = pytz.timezone(time_zones[0])
    local_time = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")

# Get coordinates and extra country info from OpenCage
key = "f2e184b6945f466796bc69ab1c518905"  # Replace with your OpenCage API key
geocoder_api = OpenCageGeocode(key)
query = str(location)
result = geocoder_api.geocode(query)

lat = result[0]['geometry']['lat']
lng = result[0]['geometry']['lng']

# Extract more details if available
country_name = result[0]['components'].get('country', 'Unknown')
continent = result[0]['components'].get('continent', 'Unknown')
currency = result[0]['annotations'].get('currency', {}).get('name', 'Unknown')
currency_symbol = result[0]['annotations'].get('currency', {}).get('symbol', 'Unknown')
country_code_iso = result[0]['components'].get('country_code', '').lower()

# Google Maps link
google_maps_link = f"https://www.google.com/maps?q={lat},{lng}"

# Styled popup HTML with flag and Google Maps link
popup_html = f"""
<div style="font-family: Arial; padding:10px; border-radius:10px; width:260px;
            background:linear-gradient(135deg, #4A90E2, #9013FE); color:white; box-shadow:0px 0px 10px rgba(0,0,0,0.3);">
    <div style="text-align:center;">
        <img src="https://flagcdn.com/w80/{country_code_iso}.png" style="border-radius:5px; margin-bottom:5px;">
        <h3 style="margin:5px 0;">📱 Phone Details</h3>
    </div>
    <p><b>📞 Number:</b> {number}</p>
    <p><b>🌍 Location:</b> {location}</p>
    <p><b>🏳️ Country:</b> {country_name}</p>
    <p><b>🌐 Continent:</b> {continent}</p>
    <p><b>📡 Carrier:</b> {service_pro}</p>
    <p><b>🕒 Local Time:</b> {local_time}</p>
    <p><b>⏳ Time Zones:</b> {', '.join(time_zones)}</p>
    <p><b>📌 Country Code:</b> {country_code}</p>
    <p><b>🔢 National Number:</b> {national_number}</p>
    <p><b>📞 Line Type:</b> {line_type}</p>
    <p><b>💱 Currency:</b> {currency} ({currency_symbol})</p>
    <p><b>📍 Coordinates:</b> {lat}, {lng}</p>
    <p><a href="{google_maps_link}" target="_blank" style="color:yellow; text-decoration:none;">📌 View on Google Maps</a></p>
</div>
"""

# Create map
myMap = folium.Map(location=[lat, lng], zoom_start=9)
folium.Marker([lat, lng], popup=folium.Popup(popup_html, max_width=300)).add_to(myMap)
myMap.save("mylocation.html")

# Print to console
print("Phone Number:", number)
print("Location:", location)
print("Country:", country_name)
print("Continent:", continent)
print("Carrier:", service_pro)
print("Time Zones:", time_zones)
print("Local Time:", local_time)
print("Country Code:", country_code)
print("National Number:", national_number)
print("Line Type:", line_type)
print("Currency:", currency, currency_symbol)
print("Coordinates:", lat, lng)
print("Google Maps Link:", google_maps_link)