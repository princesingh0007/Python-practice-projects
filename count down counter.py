# #count down counter


import time

my_time=int(input("entern time i seconds"))

for i in range(my_time,0,-1):
    second=int(i%60)
    minutes=int(i/60)%60
    hour=int(i/3600)%60
    print(f"{hour:02}:{minutes:02}:{second:02}")
    time.sleep(1)

print("party time")

