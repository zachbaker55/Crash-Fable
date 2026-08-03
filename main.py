from crashFable import game
import combat
import replit
import time

# === Game Functions ===
def game_intro(game, wait):
    print("Now playing: \u001b[31m" + game["story"] + "\u001b[0m\n")
    while wait > 0:
        print(".")
        time.sleep(1)
        wait -= 1


def get_current_location(game, current, current_location):
    global moves
    global score
    global inventory
    global currentHealth
    global maxHealth
    global respawn_location
    global visits
    for passage in game["passages"]:
        if current == passage["pid"]:
            #Set respawn location at startnode
            if current == game["startnode"]:
              respawn_location = passage
            #Add score if passage has score and not in visits
            if "score" in passage:
              if passage["pid"] not in visits:
                score += passage["score"]
            #Add moves only if coming from "" or area and going to "" or area
            if "tags" in current_location:
                if current_location["tags"] == "" or current_location[
                        "tags"] == "area":
                    if passage["tags"] == "" or passage["tags"] == "area":
                        moves += 1
            #Check passage tags
            if "clearInv" in passage:
                inventory = []
                respawn_location = passage
            if "respawn" in passage:
                respawn_location = passage
            if "giveItem" in passage:
                giveItem = give_if_not_have(passage["giveItem"])
                if (giveItem == 0):
                  print("\u001b[32mYou found " + passage["giveItem"] + "!\u001b[0m")
                  time.sleep(2)
            #Start combat if encounter and PID not visited
            if "combatEncounter" in passage:
              if passage["pid"] not in visits:
                win = combat.startFight(passage["combatEncounter"], currentHealth)
                if(win != 0):
                  maxHealth += 1
                  currentHealth = win + 1
                  print("\u001b[34mYou win! Your max health has been increased by 1!\u001b[0m")
                  if "itemDrop" in passage["combatEncounter"]:
                    wonItem = give_if_not_have(passage["combatEncounter"]["itemDrop"])
                    if (wonItem == 0):
                      print("\u001b[32mThe " + passage["combatEncounter"]["name"] + " dropped " + passage["combatEncounter"]["itemDrop"] +"!\u001b[0m")
                  time.sleep(2)
                else:
                  print("\u001b[31mYou passed out! Waking up at " + respawn_location["name"] + "...!\u001b[0m")
                  currentHealth = maxHealth
                  time.sleep(2)
                  return respawn_location
            #Check if visited, add if not
            if passage["pid"] not in visits:
              visits.append(passage["pid"])
            #Go to passage
            return passage
    return current_location


#gives item if you don't already have it
def give_if_not_have(item):
    global inventory
    alreadyHave = 0
    for i in inventory:
        if i == item:
            alreadyHave = 1
    if (alreadyHave == 0):
        inventory.append(item)
        return 0
    else:
        return 1


#Checks conditions
def check_reqItem(link):
    for item in inventory:
        if item == link["reqItem"]:
            return True
    return False


def render(passage, previous_passage):
    #if automatic or return, it will not clear the screen or print moves
    if (passage["tags"] != "automatic" and passage["tags"] != "return"):
        #Clear screen,
        replit.clear()
        #if notext, then do not display score and moves
        if (passage["tags"] != "notext"):
            print("\u001b[36mMoves: \u001b[32m" + str(moves) +
                  "\u001b[0m\u001b[36m Score: \u001b[32m" + str(score) + " \u001b[36mHealth: \u001b[32m" + str(currentHealth) + "/" + str(maxHealth) +
                  "\u001b[0m\n")
    #if automatic, clear screen IF previous passage was not also automatic
    if "tags" in previous_passage:
        if (passage["tags"] == "automatic"
                and previous_passage["tags"] != "automatic"):
            replit.clear()
    #passage only displays text if no tag is given
    if (passage["tags"] == ""):
        print("\u001b[32m" + passage["name"] + "\u001b[0m")
    print("\u001b[34m" + passage["cleanText"] + "\u001b[0m")
    #if default or notext, display options
    if (passage["tags"] == "" or passage["tags"] == "notext"):
        print("\n\u001b[36mOptions: \u001b[0m")
        selectionRemoved = 0
        for link in passage["links"]:
            if "reqItem" in link:
                if check_reqItem(link):
                    print("\u001b[32m" +
                          str(int(link["selection"]) - selectionRemoved) +
                          ") " + "\u001b[34m" + link["label"] + "\u001b[0m")
                else:
                    selectionRemoved += 1
            else:
                print("\u001b[32m" +
                      str(int(link["selection"]) - selectionRemoved) + ") " +
                      "\u001b[34m" + link["label"] + "\u001b[0m")
    #if automatic or return, sleep.
    if (passage["tags"] == "automatic"):
        if "speed" in passage:
            time.sleep(passage["speed"])
        else:
            time.sleep(1)
    if (passage["tags"] == "return"):
        time.sleep(2)


#Get input
def get_input():
    action = input("\n\u001b[31mWhat will you do?\u001b[0m\n")
    return action


def update(passage, previous_passage):
    current = ""
    failedAreaCheck = False
    #if notext or "", then get PID based on selection
    if (passage["tags"] == "" or passage["tags"] == "notext"):
        selectionRemoved = 0
        for link in passage["links"]:
            if "reqItem" in link:
                if check_reqItem(link):
                    if action == str(
                            int(link["selection"]) - selectionRemoved):
                        current = link["pid"]
                else:
                    selectionRemoved += 1
            else:
                if action == str(int(link["selection"]) - selectionRemoved):
                    current = link["pid"]
    #if automatic, then get PID based on label 'Auto'
    if (passage["tags"] == "automatic"):
        for link in passage["links"]:
            if "Auto" == link["label"]:
                current = link["pid"]
    #if return, get PID from previous passage
    if (passage["tags"] == "return"):
        if "pid" in previous_passage:
            current = previous_passage["pid"]
    #if area, get PID based on direction and label
    if (passage["tags"] == "area"):
        if action.lower() in directions:
            for link in passage["links"]:
                if directdict[action.lower()] == link["label"]:
                    if "reqItem" in link:
                        if (check_reqItem(link) == False):
                            failedAreaCheck = True
                        else:
                            print(
                                "\u001b[32mYou used the " + link["reqItem"] + " to pass.\u001b[0m"
                            )
                            time.sleep(1)
                            current = link["pid"]
                    else:
                        current = link["pid"]
    if current == "":
        if (failedAreaCheck):
            print(
                "\u001b[32mYou cannot currently go this way... but maybe with an item...\u001b[0m"
            )
        else:
            print("\u001b[32mUnknown action.\u001b[0m")
        time.sleep(1)
    return current


def is_quit():
    if action == "quit":
        quit = input(
            "\u001b[31mAre you sure you would like to quit? Progress will not be saved. Type 'yes' to quit.\u001b[0m\n"
        )
        if quit == "yes":
            return 1
        else:
            print("\u001b[31mCancelled.\u001b[0m")
            time.sleep(1)
            return 2
    return 0


def take_command(passage):
    if ("takeItem" in passage):
        taken = give_if_not_have(passage["takeItem"])
        if (taken == 0):
            print("\u001b[32mYou picked up " + passage["takeItem"] +
                  "!\u001b[0m")
        else:
            print("\u001b[32mYou already have " + passage["takeItem"] +
                  "... no reason to take more\u001b[0m")
    else:
        print("\u001b[32mThere is nothing to take!\u001b[0m")
    time.sleep(2)


def eat_command():
    global currentHealth
    global inventory
    print("\u001b[32mEat what?\u001b[0m")
    eat = input()
    for i in inventory:
        if (eat.lower() == i.lower()):
            for e in edibles:
                if (eat.lower() == e.lower()):
                    print("\u001b[32mYou ate " + i +
                          " and restored your health.\u001b[0m")
                    currentHealth = maxHealth
                    inventory.remove(i)
                    time.sleep(2)
                    return 0
            print("\u001b[32m" + i + " is inedible.\u001b[0m")
            time.sleep(2)
            return 1
    print("\u001b[32mYou do not have " + eat + ".\u001b[0m")
    time.sleep(2)
    return 1


def is_help():
    if action == "help":
        help = ""
        print(
            "\u001b[34mIn an area, in order to progress, you must creatively make use of these commands:\n'N' - Attempts to go North\n'E' - Attempts to go East\n'S' - Attempts to go South\n'W' - Attempts to go West\n'U' - Attempts to go Up\n'D'' - Attempts to go Down\n'take' - Attempts to pick up an item if there is one\n'eat' - Allows you to eat food from your inventory\n'inv' - Opens your inventory\n'quit' - Exits the game\n'help' - Brings up this information from anywhere\n\n\u001b[31mEnter any key to exit help\u001b[0m"
        )
        while help == "":
            help = input()
        replit.clear()
        return 1


def inv_check():
    if action == "inv":
        inv = ""
        print("\u001b[34mInventory:")
        if (inventory == []):
            print("  Empty")
        else:
            for i in inventory:
                print("-  " + i)
        print("Enter any key to exit inventory\u001b[0m")
        while inv == "":
            inv = input()
        replit.clear()
        return 1


def game_exit():
    replit.clear()
    print("Game shutting off...")
    time.sleep(3)
    replit.clear()



      
# === Execution ===

#Prepare game elements
game_intro(game, 1)
current = game["startnode"]
current_location = {}
moves = 0
score = 0
previous_location = {}
respawn_location = {}
directions = ["n", "e", "s", "w", "u", "d"]
directdict = {
    "n": "North",
    "e": "East",
    "s": "South",
    "w": "West",
    "u": "Up",
    "d": "Down",
}
visits = []

edibles = ["Berries", "Fish", "Snack", "Cocofruit"]
inventory = []
maxHealth = 1
currentHealth = 1

while True:
    #Set current location
    previous_location = current_location
    current_location = get_current_location(game, current, current_location)
    #Render current passage
    render(current_location, previous_location)
    #Get Action from player
    if (current_location["tags"] == "automatic"
            or current_location["tags"] == "return"):
        action = current_location["tags"] + "Act"
    else:
        action = get_input()

    #Help check
    helpAction = is_help()
    if helpAction == 1: continue
    #Inventory check
    invAction = inv_check()
    if invAction == 1: continue
    #Quit check
    quitAction = is_quit()
    if quitAction == 1: break
    elif quitAction == 2: continue
    #Take command
    if action == "take":
        takeAction = take_command(current_location)
        continue
    #Eat action
    if action == "eat":
        eatAction = eat_command()
        continue

    #Calculate what Action does
    current = update(current_location, previous_location)

game_exit()
