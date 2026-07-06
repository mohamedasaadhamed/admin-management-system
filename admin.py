admin = {"mohamed": True, "ahmed": True, "omar": True}

print("___Admin list___")
for name in admin:
    print(name, end=" -- ")
operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
while operatin not in ["e", "d", "c"]:
    print("Wrong!, It must be (D = Delete) (C = change access) (E = Exit)")
    operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
while True:
    if operatin == "e":
        print(f"The admin list is: {admin}")
        print("goodbye")
        break
    if operatin == "d":
        for name in admin:
            print(name, end=" -- ")
        user = input("Who do you want to delete?: ")
        while user not in admin:
            print("Not in the list:")
            user = input("Who do you want to delete?: ")
        del admin[user]
        print(f"admin list now is {admin}")
        operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
        while operatin not in ["e", "d", "c"]:
            print("Wrong!, It must be (D = Delete) (C = change access) (E = Exit)")
            operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
    if operatin == "c":
        for name in admin:
            print(name, end=" -- ")
        changing_access = input("Who do you want to change?: ")
        while changing_access not in admin:
            print("Not in the list! ")
            changing_access = input("Who do you want to change?: ")
        admin[changing_access] = False
        print(f"admin list now is {admin}")
        operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
        while operatin not in ["e", "d", "c"]:
            print("Wrong!, It must be (D = Delete) (C = change access) (E = Exit)")
            operatin = input("Choose an action: (D = Delete) (C = change access) (E = Exit)")
            
    


        
        
        
    
        
        





