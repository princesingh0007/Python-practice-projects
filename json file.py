# import json

import json


student = {
    "name":"Kalua ka launda",
    "age": 16,
    "job": "muth marna dusre ka "
}
file_path="C:/Users/Prince/OneDrive/Desktop/output.txt"

try:
    with open(file_path,"a") as file:
       json.dump(student,file,indent=4)
       print(f"json file'{file_path}' was created")

except Exception:
    print("loo bete hug diya na ")

def read_file(file_path):
    with open(file_path) as file:
        for line in file:
            yield line.strip()

file_path = "C:\\Users\\Prince\\OneDrive\\Desktop\\file.txt"
for line in read_file(file_path):
    print(line)




file_path = "C:\\Users\\Prince\\OneDrive\\Desktop\\file.txt"

with open(file_path) as file:
    lines = (line.strip for line in file )
    for line in lines :
        print(line)
