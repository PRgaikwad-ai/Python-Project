import time
# ct = time.strftime("%d %B %Y, %H:%M %p")
ct = int(time.strftime("%H"))
if  6 <= ct < 12:
    print(ct, "Good morning sir")
elif 12 <= ct < 15:
    print(ct, "Good Afternot sir")
elif 15 <= ct < 18:
    print(ct, "Good Evening sir")
else:
    print(ct, "Good night sir")