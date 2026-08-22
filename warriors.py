
import random
import time

print("welcome to warriors role-playing game✨")
print()
print("first choose your name")

name = input("You:")
print("great choice!")
print("now choice your clan")
print("1.thunderclan")
print("2.shadowclan")
print("3.windclan")
print("4.shadowclan")
print("choice (1 in 4)")
clan = input("You:")

if clan == "1":
    print(f"welcome to thunderclan {name}")
    clan = "thunderclan"
elif clan == "2":
    print(f"brave choice young one")
    clan = "shadowclan"
elif clan == "3":
    print(f"welcome to the moors {name}")
    clan = "windclan"
elif clan == "4":
    print(f"ready to catch fish {name}")
    clan = "riverclan"

 
