def Identify():
    #print("Identify function called")
    # Add your identification logic here    
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    BengalID = input("Enter your Bengal ID: ")
    Identity = {
        "Name": name,
        "Age": age,
        "Bengal ID": BengalID
    }

    print("Identity Information:")
    print("Name: ", Identity["Name"])
    print("Age: ", Identity["Age"])
    print("Bengal ID: ", Identity["Bengal ID"])

Identify()

