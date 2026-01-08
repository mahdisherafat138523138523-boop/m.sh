coffee = ["Cafe latte", "Caffe americano", "Espresso", "Cappuccino", "MACCHITO"]
choice = int(input("enter a number betwen 0 and 4"))
try:
    print(coffee[choice])
except:
    print("invalid number")
finally:
    print("have a good day")
    