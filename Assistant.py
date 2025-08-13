import webbrowser
print("1. Open Google")
print("2. Open Youtube")
print("3. Open Chess")
user = input("Assistant : Enter Your Choice (1,2,3) : ")
if user == "1":
    webbrowser.open("www.google.com")
elif user == "2":
    webbrowser.open("www.youtube.com")
elif user == "3":
    webbrowser.open("www.chess.com")
print("Assistant : Thank You, Bye.")