arr=[]
with open("nyc_weather.csv","r") as f:
    for line in f:
        tokens=line.split(",")
        #print(tokens)
        try:
            temperature=int(tokens[1])
            arr.append(temperature)
        except:
            print("Invalid data:",tokens[1])

print(arr)
print("average temp of first week:",sum(arr[0:7])/len(arr[0:7]))

print("max temp of the first 10 days:",max(arr[0:10]))



