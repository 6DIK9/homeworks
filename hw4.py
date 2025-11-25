import json

def temperature_report(data):
    for i in data:
        data[i] = (sum(data[i])/len(data[i]))
    maxi = max(data, key=lambda x: data[x])
    mini = min(data, key=lambda x: data[x])
    return {"avarages": data, "hottest": maxi, "coldest": mini}

with open("temps.json",'r') as f:
    data = json.load(f)
print(temperature_report(data))