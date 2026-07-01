import random
import csv
import time

file = open("sensor_data.csv","w",newline="")
writer = csv.writer(file)

writer.writerow(["Temperature","Humidity","Status"])

for i in range(10):

    temp = random.randint(20,40)
    humidity = random.randint(40,80)

    if temp > 30:
        status = "Fan ON"
    else:
        status = "Fan OFF"

    print(
        "Temperature:",temp,
        "Humidity:",humidity,
        "Status:",status
    )

    writer.writerow([temp, humidity, status])

    time.sleep(2)

file.close()

print("Data saved successfully")