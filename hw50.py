from tkinter import *
from tkinter import messagebox
import requests
import json

root = Tk()
root.title("World Explorer - Country Finder")
root.geometry("450x550")
root.configure(bg="#2C3E50")  

def city_details():
    capital_city = city_entry.get().strip()
    
    if not capital_city:
        messagebox.showwarning("Input Error", "Please enter a capital city name.")
        return

    api_url = f"requests.get(){capital_city}"
    
    try:
        response = requests.get(api_url)
        
        if response.status_code == 404:
            messagebox.showerror("Not Found", f"Could not find any country with capital '{capital_city}'.")
            return
        country_data = response.json()[0] 
        
        country_name = country_data.get('name', {}).get('common', 'N/A')
        
        region = country_data.get('region', 'N/A')
        
        languages_dict = country_data.get('languages', {})
        languages_list = list(languages_dict.values())
        languages = ", ".join(languages_list) if languages_list else 'N/A'
        
        population_raw = country_data.get('population', 0)
        population = f"{population_raw:,}" if population_raw else 'N/A'
        
        area_raw = country_data.get('area', 0)
        area = f"{area_raw:,} sq km" if area_raw else 'N/A'
        
        lbl_country.config(text=f"Country: {country_name}")
        lbl_region.config(text=f"Region: {region}")
        lbl_language.config(text=f"Language: {languages}")
        lbl_population.config(text=f"Population: {population}")
        lbl_area.config(text=f"Area: {area}")

    except requests.exceptions.ConnectionError:
        messagebox.showerror("Connection Error", "Failed to connect to the internet.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")


heading = Label(root, text="Capital City Name", font=("Helvetica", 20, "bold"), bg="#2C3E50", fg="#FFFFFF")
heading.pack(pady=25)

city_entry = Entry(root, font=("Helvetica", 14), width=25, justify="center")
city_entry.pack(pady=10)


btn_search = Button(root, text="City Details", font=("Helvetica", 12, "bold"),bg="#F1C40F",fg="#2C3E50",relief="flat", activebackground="#F39C12",command=city_details)
btn_search.pack(pady=15)


info_frame = Frame(root, bg="#34495E", bd=2, relief="groove")
info_frame.pack(pady=20, padx=30, fill="both", expand=True)

lbl_config = {"font": ("Helvetica", 12, "bold"), "bg": "#34495E", "fg": "#ECF0F1", "anchor": "w"}

lbl_country = Label(info_frame, text="Country: ", **lbl_config)
lbl_country.pack(fill="x", padx=20, pady=15)

lbl_region = Label(info_frame, text="Region: ", **lbl_config)
lbl_region.pack(fill="x", padx=20, pady=15)

lbl_language = Label(info_frame, text="Language: ", **lbl_config)
lbl_language.pack(fill="x", padx=20, pady=15)

lbl_population = Label(info_frame, text="Population: ", **lbl_config)
lbl_population.pack(fill="x", padx=20, pady=15)

lbl_area = Label(info_frame, text="Area: ", **lbl_config)
lbl_area.pack(fill="x", padx=20, pady=15)

root.mainloop()