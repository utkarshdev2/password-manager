import json


input = input("What website? = ")
print("Fetching data for ", input)

with open("myData.json", "r") as data_file:
    data = json.load(data_file)
    fetched = data[input]

print(f"Here's the data for {input}: {fetched}")
print(fetched['email'])

