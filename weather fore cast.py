import requests
from tkinter import *

myframe = Tk()
myframe.title("Weather Forecast")
myframe.geometry("900x300")

input_frame = Frame(myframe)
input_frame.pack(pady=10, anchor="w", padx=120) 

city_label = Label(
    input_frame,
    text="Location:",
    font=("Helvetica", 16, "bold"),
    width=12,
    height=2
)
city_label.pack(side=LEFT, padx=5, pady=5)
city_entry = Entry(input_frame, width=25, font=("Helvetica", 12))
city_entry.pack(side=LEFT, padx=5, pady=5, ipady=5)


def get_weather():
    city = city_entry.get()
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url)
        data = response.json()
         
        current = data["current_condition"][0]
        temp = current["temp_C"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]
        pressure = current["pressure"]
        precipitation = current["precipMM"]
    
        weather_info = (
            f"Temperature: {temp}°C\n\n"
            f"Humidity: {humidity}%\n\n"
            f"Wind Speed: {wind_speed} km/h\n\n"
            f"Pressure: {pressure} hPa\n\n"
            f"Precipitation: {precipitation} mm"
        )
        result_label.config(text=weather_info)
    except Exception as e:
        result_label.config(text="Error fetching data")
search_button = Button(
    input_frame,
    text="Search",
    command=get_weather,
    width=12,
    height=2
)
search_button.pack(side=LEFT, padx=20, pady=10)
result_label = Label(
    myframe,
    text="",
    font=("Helvetica", 13, "bold"),
    fg="darkgreen",
    justify="left",
    anchor="w"
)
result_label.pack(pady=15, anchor="w", padx=120)  
myframe.mainloop()