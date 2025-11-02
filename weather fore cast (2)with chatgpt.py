import requests
from tkinter import *
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title(" Weather Forecast")
        self.root.geometry("950x400")
        self.root.configure(bg="#eaf6ff")  

        self.create_widgets()

    def create_widgets(self):
        
        input_frame = Frame(self.root, bg="#eaf6ff")
        input_frame.pack(pady=20, anchor="w", padx=120)

        
        city_label = Label(
            input_frame,
            text="Location:",
            font=("Helvetica", 16, "bold"),
            bg="#eaf6ff",
            fg="#003366",
            width=12,
            height=2
        )
        city_label.pack(side=LEFT, padx=5, pady=5)

       
        self.city_entry = Entry(input_frame, width=25, font=("Helvetica", 12))
        self.city_entry.pack(side=LEFT, padx=5, pady=5, ipady=5)

        
        search_button = Button(
            input_frame,
            text="Search",
            command=self.get_weather,
            bg="#4da6ff",
            fg="white",
            activebackground="#1a75ff",
            font=("Helvetica", 12, "bold"),
            width=12,
            height=2,
            cursor="hand2",
            relief="raised"
        )
        search_button.pack(side=LEFT, padx=20, pady=10, ipady=5)

    
        self.result_label = Label(
            self.root,
            text="",
            font=("Helvetica", 13, "bold"),
            fg="#004d26",
            bg="#eaf6ff",
            justify="left",
            anchor="w"
        )
        self.result_label.pack(pady=15, anchor="w", padx=120)

    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            self.result_label.config(
                text=" Please enter a city name.",
                fg="red"
            )
            return

        url = f"https://wttr.in/{city}?format=j1"
        self.result_label.config(text=" Fetching data...", fg="#003366")
        self.root.update_idletasks()

        try:
            response = requests.get(url)
            data = response.json()

            if "current_condition" not in data:
                raise ValueError("Invalid data")

            current = data["current_condition"][0]

        
            temp = current["temp_C"]
            humidity = current["humidity"]
            wind_speed = current["windspeedKmph"]
            pressure = current["pressure"]
            precipitation = current["precipMM"]

            now = datetime.now().strftime("%Y-%m-%d %H:%M")
            header = f" {city.capitalize()} — {now}\n\n"

            weather_info = (
                f"{header}"
                f" Temperature: {temp}°C\n\n"
                f" Humidity: {humidity}%\n\n"
                f" Wind Speed: {wind_speed} km/h\n\n"
                f" Pressure: {pressure} hPa\n\n"
                f" Precipitation: {precipitation} mm"
            )

            self.result_label.config(text=weather_info, fg="#004d26")

        except Exception:
            self.result_label.config(
                text=" Could not fetch weather data. Please check the city name.",
                fg="red"
            )
root = Tk()
app = WeatherApp(root)
root.mainloop()