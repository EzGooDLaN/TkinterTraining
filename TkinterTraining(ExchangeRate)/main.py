import customtkinter as ctk
import requests

API_KEY = '30d85caac345a1d69b0dfa18'


def get_rates():
    url = f' https://v6.exchangerate-api.com/v6/30d85caac345a1d69b0dfa18/latest/USD&apikey={API_KEY}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        rates = {
            'Евро': 1 / data['rates']['EUR'],
            'Доллар': 1 / data['rates']['USD'],
            'Тенге': 1 / data['rates']['KZT']
        }
        return rates
    except Exception as e:
        print("Ошибка загрузки курса:", e)
        return None


def showrate(currency):
    global exchange_rates
    if not exchange_rates:
        exchange_rates = get_rates()
        if not exchange_rates:
            label.configure(text='Ошибка получения данных')
            return
    rate = exchange_rates[currency]
    label.configure(text=f"Курс {currency} к рублю: {rate:.2f}")


ctk.set_appearance_mode("dark")  # тема фона
ctk.set_default_color_theme("blue")  # тема цвета


app = ctk.CTk()  
app.title("Курс валют к рублю")
app.geometry("300x200")  


exchange_rates = None


btn_euro = ctk.CTkButton(app, text="Евро", command=lambda: showrate('Евро'))
btn_usd = ctk.CTkButton(app, text="Доллар", command=lambda: showrate('Доллар'))
btn_tenge = ctk.CTkButton(app, text="Тенге", command=lambda: showrate('Тенге'))


btn_euro.pack(pady=5, padx=10)
btn_usd.pack(pady=5, padx=10)
btn_tenge.pack(pady=5, padx=10)


label = ctk.CTkLabel(app, text="")
label.pack(pady=10)


app.mainloop()
