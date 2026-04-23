import random
import math
import numpy as np
import pandas as pd

roll_no = int(input("Enter your roll no. :"))
print(roll_no)
def city_data(n):
    data = []

    for i in range(1, n + 1):
        record = {
            "zone": i,
            "traffic": random.randint(0, 100),
            "air_quality": random.randint(0, 300),
            "energy": random.randint(0, 500)
        }
        data.append(record)
    data[0]["air_quality"] = 290
    data[1]["traffic"] = 0
    data[2]["traffic"] = 100

    return data

def zone_classification(x):
    traffic = x["traffic"]
    aqi = x["air_quality"]
    energy = x["energy"]

    if aqi > 200 or traffic > 80:
        return "High Risk"
    elif energy > 400:
        return "Energy Critical"
    elif traffic < 30 and aqi < 100:
        return "Safe Zone"
    else:
        return "Moderate"

def traffic_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j]["traffic"] > data[j + 1]["traffic"]:
                temp = data[j]
                data[j] = data[j + 1]
                data[j + 1] = temp
    return data
def city_decision(avg_risk):
    if avg_risk < 80:
        return "City Stable"
    elif avg_risk < 140:
        return "Moderate Risk"
    elif avg_risk < 200:
        return "High Alert"
    else:
        return "Critical Emergency"
zones = random.randint(15, 20)
city_info = city_data(zones)
if roll_no % 3 == 0:
    random.shuffle(city_info)
else:
    city_info = traffic_sort(city_info)
for item in city_info:
    item["category"] = zone_classification(item)
df = pd.DataFrame(city_info)
risk_scores = []
for i in range(len(df)):
    score = (
        df.loc[i, "traffic"] * 0.35 +
        df.loc[i, "air_quality"] * 0.45 +
        df.loc[i, "energy"] * 0.20
    )
    risk_scores.append(score)
df["risk_score"] = risk_scores
df["sqrt_risk"] = df["risk_score"].apply(math.sqrt)
matrix = df[["traffic", "air_quality", "energy"]].values
Avg_values = np.mean(matrix, axis=0)
risk_list = []
for i in range(len(df)):
    risk_list.append((df.loc[i, "zone"], df.loc[i, "risk_score"]))
for i in range(len(risk_list)):
    for j in range(0, len(risk_list) - i - 1):
        if risk_list[j][1] < risk_list[j + 1][1]:
            temp = risk_list[j]
            risk_list[j] = risk_list[j + 1]
            risk_list[j + 1] = temp
top3 = risk_list[:3]
max_risk = max(df["risk_score"])
avg_risk = np.mean(df["risk_score"])
min_risk = min(df["risk_score"])
risk_tuple = (max_risk, avg_risk, min_risk)
threshold = 180
print("\nMULTI FACTOR RISK ZONES:")
for i in range(1, len(df)):
    if df.loc[i, "risk_score"] > threshold:
        if df.loc[i, "air_quality"] > df.loc[i - 1, "air_quality"]:
            print("Zone", df.loc[i, "zone"])
print("\nSTABLE TRAFFIC ZONES:")
traffic_variance = np.var(df["traffic"])
if traffic_variance < 500:
    print("Low Traffic Variance -> Stable Flow")
else:
    print("Traffic Flow Unstable")
print("\nCRITICAL CLUSTERS:")
for i in range(len(df) - 1):
    if df.loc[i, "risk_score"] > threshold and df.loc[i + 1, "risk_score"] > threshold:
        print("Zones", df.loc[i, "zone"], "and", df.loc[i + 1, "zone"])
print("\nCity Dataframe:\n")
print(df)
print("\nMEAN VALUES:")
print("Traffic Mean =", Avg_values[0])
print("AQI Mean =", Avg_values[1])
print("Energy Mean =", Avg_values[2])
print("\nTop 3 Worst Zones:")
for item in top3:
    print("Zone:", item[0], " Risk Score:", round(item[1], 2))
print("\nRisk Tuple:")
print(risk_tuple)
print("\nFinal System Decision:")
print(city_decision(avg_risk))
print("\nUnique Insight:")
print("A smart city is one that uses real-time data to keep citizens safe, resources efficient, and smooth traffic.")