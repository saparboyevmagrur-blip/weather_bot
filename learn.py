# API - Application Programming Interface
# request(so'rov) # response(javob)
# JSON (JavaScript Object Notation)
# HTTP / HTTPS request methods:
# 1. GET(data olish) 
# 2. POST(data yuborish)
# 3. PUT/PATCH(bor datani yangilash)
# 4. DELETE(datani o'chirib)
import requests
# Make a request
city_name = input("Xohlagan shahar nomini kiriting: ")
API_KEY = "YOUR_KEY"
response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&units=metric&appid={API_KEY}")
# Get data as JSON
if response.status_code == 200:
    data = response.json()['main']['temp']
    print(f"Bugun {city_name}da {data} gradus ob-havo")
else:
    print("Topilmadi")