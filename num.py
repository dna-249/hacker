from phonenumbers.geocoder import  description_for_number 
from phonenumbers.carrier import name_for_number
import phonenumbers
from opencage.geocoder import OpenCageGeocode
import folium

def check():
    parse = phonenumbers.parse("+2348085943776")

    geo = description_for_number(parse,"en")
    name = name_for_number(parse,"en")

    key = "064b36dcd581488090e4f42c3126cebc"

    geocoder = OpenCageGeocode(key)
    location   = geocoder.geocode(str(geo))

    lat = location[0]["geometry"]["lat"]
    lng = location[0]["geometry"]["lng"]

    map = folium.Map(location=[lat,lng],zoom_start=9)
    folium.Marker([lat,lng], popup=location).add_to(map)
    map.save("map.html")
