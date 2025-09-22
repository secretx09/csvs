#I used a youtube video to make this
import csv
import matplotlib.pyplot as plt
from datetime import datetime

file_name = "sitka_weather_2014.csv"

with open (file_name) as f: 
    reader = csv.reader(f)
    header_row = next(reader)

    dates, highs, lows = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[0], '%Y-%m-%d') #04/29/2024
        dates.append(current_date)
        high = int(row[1])
        highs.append(high)
        low = int(row[3])
        lows.append(low)

plt.style.use('fivethirtyeight')
fig, ax = plt.subplots()
ax.plot(dates, highs, c='red', alpha = 0.5)
ax.plot(dates, lows, c='blue', alpha = 0.5)
ax.fil_between(dates, highs, lows, facecolor="blue", alpha = 0.1)

ax.set_title("Daily Highs for Sitka 2014", fontsize = 24)
ax.set_xlabel("", fontsize = 16)
ax.set_ylabel("Temperature (F)", fontsize = 16)
ax.tick_params(axis = 'both', which = 'major', labelsize = 16)

plt.show()