import time 
hours = time.strftime("%H")
minutes = time.strftime("%M")
seconds = time.strftime("%S")

print(hours,":",minutes,":",seconds)

if hours <= "11":
    print("Assistant : Good Morning Sir!")
elif hours <= "17":
    print("Assistant : Good Afternoon Sir!")
elif hours <= "20":
    print("Assistant : Good Evening Sir!")
elif hours <= "23":
    print("Assistant : Good Night Sir!")