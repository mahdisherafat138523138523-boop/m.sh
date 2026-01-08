pin=input("Enter your 4-digit pin: ")
try:
    number : int(pin)
    if len(pin) == 4:
        print("PIN created")
    else:
        print("PIN must be 4 digits")
except:
            print("please enter a number")