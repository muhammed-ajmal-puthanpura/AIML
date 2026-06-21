Weather_dic={}
with open("nyc_weather.csv","r") as f:
    for line in f:
        tokens=line.split(",")
        #print(tokens)
        day=tokens[0]
        try:
            temperature=int(tokens[1])
            Weather_dic[day]=temperature
        except:
            print("Invalid data:",tokens[1])
    
print(Weather_dic)

print("average temp of first week:",sum(list(Weather_dic.values())[0:7])/len(list(Weather_dic.values())[0:7]))
print("max temp of the first 10 days:",max(list(Weather_dic.values())[0:10]))
print("Weather on jan9",Weather_dic["Jan 9"])
print("Weather on jan 4",Weather_dic["Jan 4"])