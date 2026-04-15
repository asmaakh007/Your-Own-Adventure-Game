bag=[]
print("**************************Your Own Adventure Game***************************")
def kitchen(bag):
    print("______________you are in the kitchen_________________")
    choice=input("would you like to take a fruit (yes?no)")
    if choice.lower()=="yes":
        fruit=input("which fruit?")
        bag.append(fruit)
        print(f"your bag has{bag}")

    move=input("move to room? (yes/no)")
    if move.lower()=="yes":
        room(bag)


def room (bag):
    print("________________you are in the room__________________")
    book=input("would you like to read a book? (yes/no)")
    if book=="yes":
        bag.append("book")
        print("you took a book!")
    move=input("move to the hallway?(yes/no)")
    if move=="yes":
        hallway(bag)



def hallway (bag):
    print("_______________you are in the hallway_________________")
    print(f"final bag contents: {bag}")
    print("end the game")
kitchen(bag)