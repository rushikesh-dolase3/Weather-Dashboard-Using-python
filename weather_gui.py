import tkinter as tk
from PIL import Image, ImageTk
import requests
import io


API_KEY = "3a62c26e00d86ae66af1767b40a8fc68"
REFRESH_INTERVAL = 5 * 60 * 1000
BACKGROUND_IMAGE = "elliott-colburn-vr_in5tvlVE-unsplash.jpg"

def get_weather():
    city_name = city_entry.get()
    if not city_name:
        return

    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city_name, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            weather_desc = data['weather'][0]['description'].capitalize()
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            icon_code = data['weather'][0]['icon']

            canvas.itemconfig(weather_text_id,
                              text=f"{city_name}\nTemperature: {temp}°C\nWeather: {weather_desc}\n"
                                   f"Humidity: {humidity}%\nWind Speed: {wind_speed} m/s")

            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            icon_data = requests.get(icon_url).content
            icon_image = Image.open(io.BytesIO(icon_data)).resize((100, 100))
            icon_photo = ImageTk.PhotoImage(icon_image)

            canvas.icon_photo = icon_photo

            canvas.coords(weather_icon_id, screen_width//2, 350)
            canvas.itemconfig(weather_icon_id, image=icon_photo)

        else:
            canvas.itemconfig(weather_text_id, text="City not found or API error!")

    except requests.exceptions.RequestException:
        canvas.itemconfig(weather_text_id, text="Error connecting to API!")

    root.after(REFRESH_INTERVAL, get_weather)

root = tk.Tk()
root.title("Weather Dashboard")
root.state('zoomed')

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

bg_image = Image.open(BACKGROUND_IMAGE).resize((screen_width, screen_height))
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


canvas = tk.Canvas(root, width=screen_width, height=screen_height, highlightthickness=0)
canvas.place(x=0, y=0)

canvas_bg = ImageTk.PhotoImage(bg_image)
canvas.create_image(0, 0, anchor="nw", image=canvas_bg)

weather_text_id = canvas.create_text(screen_width//2, 200, text="", fill="white",
                                     font=("Arial", 24), anchor="center", justify="center")
weather_icon_id = canvas.create_image(screen_width//2, 350, image=None)


font_size = max(16, screen_width // 60)
city_entry = tk.Entry(root, font=("Arial", font_size), width=25, justify="center", bg="white")
city_entry.place(relx=0.5, y=50, anchor="center")

tk.Button(root, text="Get Weather", font=("Arial", font_size), command=get_weather).place(relx=0.5, y=110, anchor="center")

root.mainloop()
