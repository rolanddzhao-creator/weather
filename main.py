import requests, smtplib, os
my_email = os.environ.get("MY_EMAIL")
my_password = os.environ.get("MY_PASSWORD")
lay_email = os.environ.get("LAY_EMAIL")

OWN_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("API_KEY")
weather_params = {
    "lat": 43.897095,
    
    "lon": 78.865791,
    "appid": api_key,
    "cnt": 12
}

data = requests.get(OWN_Endpoint, params=weather_params)
data.raise_for_status()
weather_type = []
weather = data.json()

for hour_data in weather["list"]:
    code = hour_data["weather"][0].get("id")
    print(code)
    if code <= 599:
        
        weather_type.append("raining")
    elif 600 <= code <= 700:
        weather_type.append("snowing")
    elif 750 <= code or 710 >= code <= 740:
        
        weather_type.append("clear/deadly")
    else:
        weather_type.append("foggy")
if "raining" in weather_type:
    
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.ehlo()
        connection.starttls()
        connection.ehlo()
        
        connection.login(user=my_email, password=my_password)
        msg = "Subject: Best weather provider\n\n its gonna rain in the next 12 hours!"
        connection.sendmail(from_addr=my_email, to_addrs=lay_email, msg=msg)
elif "clear/deadly" in weather_type:
    
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.ehlo()
        connection.starttls()
        connection.ehlo()
        
        connection.login(user=my_email, password=my_password)
        msg = "Subject: Best weather provider\n\n its either some nice weather or dangerous if you go outside in the next 12 hours!"
        connection.sendmail(from_addr=my_email, to_addrs=lay_email, msg=msg)
elif "snowing" in weather_type:
    
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.ehlo()
        connection.starttls()
        connection.ehlo()
        
        connection.login(user=my_email, password=my_password)
        msg = "Subject: Best weather provider\n\n in the next twelve hours its gonna be snowy and cold at some point"
        connection.sendmail(from_addr=my_email, to_addrs=lay_email, msg=msg)
elif "foggy" in weather_type:
    
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.ehlo()
        connection.starttls()
        connection.ehlo()
        
        connection.login(user=my_email, password=my_password)
        msg = "Subject: Best weather provider\n\n in the next twelve hours its gonna be foggy and unclear at some point"
        connection.sendmail(from_addr=my_email, to_addrs=lay_email, msg=msg)
with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
    
    connection.ehlo()
    connection.starttls()
    connection.ehlo()
    connection.login(user=my_email, password=my_password)
    
    connection.sendmail(from_addr=my_email, to_addrs=lay_email, msg=msg)
