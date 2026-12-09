from os import system

system("clear||cls")

print("Welcome to Cameron and Hanson's amazing NOODLE FACTORY!\n\nOne more step, please enter the password below for entry! The password is ABSOLUTELY POSITIVELY NOT 1234 ! PLEASE STOP GUESSING THIS!\n")
password = input('Enter the password:')

if password != "1234":
    print("ACCESS DENIED! GOODBYE! NEXT TIME DEFINITELY DO NOT ENTER 1234!")

if password == "1234":
    print("Welcome in! What is the purpose of your visit today?\n")
    print("1. Buy noodles for personal consumption.")
    print("2. Buy noodles for my resturant!")
    choice1 = input("Make a Choice (1 or 2):")
    if choice1 == "1":
        print("Oh... Sure! Our representative will escort you to the gift shop!\n")
        print("1. Follow the representative to the gift shop\n\n2. Charge behind the factory doors to get those tasty noodles in bulk!")
        choice1_2= input("Make a Choice (1 or 2):")
        if choice1_2 == "1":
            print("You arrive in the gift shop, and are presented with a wide selection of noodles to buy. What noodles will you buy?")
            print("1. Sweet Succulent Soba $10/500g\n2. Life-Changing Lamian $15/500g\n3. Spectacular Spaghetti with 24k gold flakes $1342/500g")
            choice1_3 = input("Make a choice (Soba, Lamian, or Spaghetti):").lower()
            if choice1_3 == "soba":
                print("You walk out with your fiancially responsible and tasty soba. Noodle factory visit: Successful!")
            elif choice1_3 == "lamian":
                print("Lamian! Good choice! You walk out with your fresh hand-pulled noodles, ready to devour them!")
            elif choice1_3 == "spaghetti":
                print("Oh my goodness... you get a call from your bank. That was incredibly greedy and irresponsible of you. To be continued.. Pt. 2 titled \"Cameron and Hanson's financial advisory ventures\"")
            elif choice1_3 != "soba" or "lamian" or "spaghetti":
                print(f"Sorry, we don't have {choice1_3} in stock! Have a nice day!")
        if choice1_2 == "2":
            print("You sprint into the noodle factory, but there is a fork in the road. On your left seems to be the massive noodle mixers, and on your right you see the oven area.\nWill you go right or left?")
            choice1_4 = input("Pick a direction!:").lower()
            if choice1_4 == "left":
                print("You head towards the dough mixing area, but slip on some loose lamian on the floor. You are tragically sent flying into the mixer, and we will let your imagination fill in the rest. Maybe next time you could be a peaceful, unproblematic noodle fanatic.")
            if choice1_4 == "right":
                print("You head to the right, towards the oven area. There is nowhere to go except burning hot ovens. You are cornered from all sides, and are arrested. But hey, at least you get some lamian in the back of the cop car!")

    if choice1 == "2":
        print("Oh my goodness, thank you for bringing your business to us! Let us give you a tour of the factory, and then we will discuss pricing!")






