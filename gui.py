import requests
import customtkinter as ctk
from tkinter import messagebox

# Read your API key
with open("api.key") as f:
    api_key = f.read().strip()

# Set theme and appearance
ctk.set_appearance_mode("system")   # "dark" or "light" or "system"
ctk.set_default_color_theme("blue")

# Function to get weather
def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    try:
        url = f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
        response = requests.get(url)
        data = response.json()

        if "error" in data:
            messagebox.showerror("Error", data["error"]["message"])
            return

        result = f"""
🌍 Location: {data['location']['name']}, {data['location']['region']}, {data['location']['country']}
🕒 Local Time: {data['location']['localtime']}
📍 Lat: {data['location']['lat']} | Lon: {data['location']['lon']}

🌡 Temperature: {data['current']['temp_c']}°C
☀️ Condition: {data['current']['condition']['text']}
💨 Wind: {data['current']['wind_kph']} km/h
💧 Humidity: {data['current']['humidity']}%
☁️ Cloud Cover: {data['current']['cloud']}%
🌫 Visibility: {data['current']['vis_km']} km
🌈 UV Index: {data['current']['uv']}
        """
        result_box.configure(state="normal")
        result_box.delete("1.0", "end")
        result_box.insert("end", result.strip())
        result_box.configure(state="disabled")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# --- GUI Window Setup ---
app = ctk.CTk()
app.title("🌤 Modern Weather App")
app.geometry("520x600")

title_label = ctk.CTkLabel(app, text="🌤 Weather App", font=("Helvetica", 24, "bold"))
title_label.pack(pady=20)

city_entry = ctk.CTkEntry(app, placeholder_text="Enter city name...", width=300, height=40, font=("Helvetica", 14))
city_entry.pack(pady=10)

search_btn = ctk.CTkButton(app, text="Get Weather", width=180, height=40, command=get_weather)
search_btn.pack(pady=10)

result_box = ctk.CTkTextbox(app, width=460, height=380, font=("Consolas", 12))
result_box.pack(pady=10)
result_box.configure(state="disabled")

app.mainloop()
