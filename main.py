import os
import json

# ~~~~~~~~ Declaration of Constants ~~~~~~~~
COMMANDS = [
    {"command":"exit","description":"Exits the game (see also \"quit\")"},
    {"command":"go","description":"Moves the player. Useage: \"go [destination]\". (see also \"move\")"},
    {"command":"help","description":"Displays all known commands"},
    {"command":"inv","description":"Displays the contents of your inventory (see also \"inventory\")"},
    {"command":"inventory","description":"Displays the contents of your inventory (see also \"inv\")"},
    {"command":"look","description":"Displays description of current location. Can be told what to look at (\"look [item]\")"},
    {"command":"move","description":"Moves the player. Useage: \"move [destination]\". (see also \"go\")"},
    #{"command":"put","description":"Places an item in something that can act as a container. Useage: \"put [item1] [item2]\""},
    {"command":"quit","description":"Exits the game (see also \"exit\")"},
    #{"command":"save","description":"Saves the game state"},
    {"command":"take","description":"Puts the item in your inventory. Useage: \"take [item]\""},
    {"command":"use","description":"Applies an item to another or something in a room. Items can be used without having them in your inventory. Order of application matters. Useage: \"use [item1] [item2]\""},
]

# ~~~~~~~~ Declaration of Functions ~~~~~~~~

def depth_search(items, target):   # items is a dictionary of objects but target is just the id of the item being searched for. Returns item in question but leaves it there, otherwise returns an empty item
    for c in items:
        if c == target:
            return items[c]
        else:
            if "contents" in items[c] and ("locked" not in items[c]["tags"] or ("locked" in items[c]["tags"] and not items[c]["tags"]["locked"])):
                return depth_search(items[c]["contents"], target)
    else:
        return {}
def depth_search_pop(items, target):   # "items" is a dictionary of objects but target is just the id of the item being searched for. Returns *and pops* item in question else returns an empty item.
    for c in items:
        if c == target:
            return items.pop(c)
        else:
            if "contents" in items[c] and ("locked" not in items[c]["tags"] or ("locked" in items[c]["tags"] and not items[c]["tags"]["locked"])):
                return depth_search_pop(items[c]["contents"], target)
    else:
        return {}
def depth_search_put(items, target, tag, value):
    for c in items:
        if c == target:
            items[c]["tags"][tag] = value
        else:
            if "contents" in items[c] and ("locked" not in items[c]["tags"] or ("locked" in items[c]["tags"] and not items[c]["tags"]["locked"])):
                depth_search_put(items[c]["contents"], target, tag, value)

def look(game, page, player, command=["look"]): # Looks generally. "command" is a List of the player's entered text
    if len(command)>1:  # the player wants to examine an item in their inventory or a prop in the room
        # describe item in inventory
        item = depth_search(player["inventory"], command[1])
        if item:
            print("In your inventory you see this {0}: \"{1}\"".format(command[1],describe(game, page, player, item)))
        # describe prop in room
        else:
            item = depth_search(game["pages"][page]["props"], command[1])
            if item:
                print("You see a {0} here: \"{1}\"".format(command[1],describe(game, page, player, item)))
            else:
                print("You don't see a {0} around here.".format(command[1]))
    else:   # the player wants to examine the room itself
        print(describe(game, page, player))
        
def describe(game, page, player, item={}): #    Describes either an item or the room itself but only uses certain parts of the string if a matching Prop is in the room or if an item has a matching tag. The "description" object in the data structure must be in this format:  ["text with {tag}",{"tag":[["disabled prop in room","enabled prop in room"],["disabled item in inv","enabled item in inv"]]. It will be used in the format_map function.
    description = ""
    applicable = {}
    if item:
        if type(item["description"]) is list and len(item["description"])>1: # if formatting is correct for conditional sections
            for d in item["description"][1]:
                if d in game["pages"][page]["props"]: # exists in room
                    if ("locked" in game["pages"][page]["props"][d]["tags"] and game["pages"][page]["props"][d]["tags"]["locked"]): # in-room locked
                        applicable[d] = item["description"][1][d][0][1] # show in-room locked description
                    else: # in-room unlocked
                        applicable[d] = item["description"][1][d][0][0] # show in-room unlocked description
                elif d in player["inventory"]: # exists in iventory
                    if "locked" in player["inventory"][d]["tags"] and player["inventory"][d]["tags"]["locked"]: # in-inv locked
                        applicable[d] = item["description"][1][d][1][1] # show in-inv locked description
                    else: # in-inv unlocked
                        applicable[d] = item["description"][1][d][1][0] # show in-inv unlocked description
                elif d in item["tags"]: # exists in item itself
                    if item["tags"][d]: # in-item truthy
                        applicable[d] = item["description"][1][d][1][1] # show in-inv locked description
                    else: # in-item falsy
                        applicable[d] = item["description"][1][d][1][0] # show in-inv unlocked description
                else: # doesn't exist
                    applicable[d] = ""
            description = item["description"][0].format_map(applicable)
        # if item has contents, display only if unlocked
        if "contents" in item and (("locked" not in item["tags"]) or ("locked" in item["tags"] and not item["tags"]["locked"])): # is unlocked
            if len(item["contents"]) > 0:
                description += "\nIt also contains the following:"
                description += display_inventory(game, page, player, item["contents"])
            else:
                description += " It's empty"
    else: # look at room
        for d in game["pages"][page]["description"][1]:
            if d in game["pages"][page]["props"]:# exists in room
                if "locked" in game["pages"][page]["props"][d]["tags"] and game["pages"][page]["props"][d]["tags"]["locked"]: # in-room locked
                    applicable[d] = game["pages"][page]["description"][1][d][0][1] # show in-room locked description
                else: # in-room unlocked
                    applicable[d] = game["pages"][page]["description"][1][d][0][0] # show in-room unlocked description
            elif d in player["inventory"]: # exists in iventory
                if "locked" in player["inventory"][d]["tags"] and player["inventory"][d]["tags"]["locked"]: # in-inv locked
                    applicable[d] = game["pages"][page]["description"][1][d][1][1] # show in-inv locked description
                else: # in-inv unlocked
                    applicable[d] = game["pages"][page]["description"][1][d][1][0] # show in-inv unlocked description
            else: # description tag not in room or inv
                applicable[d] = ""
        description = game["pages"][page]["description"][0].format_map(applicable)
    return description

def display_inventory(game, page, player, inv):
    description = ""
    for item in inv:
        description += "\n{0}\t\"{1}\"".format(item.capitalize(),describe(game, page, player, inv[item]))
    return description

def game_query(pathway):
    games = []
    for g in os.scandir(pathway):
        if g.is_file():
            name = g.name.split("_")[0]
            desc = g.name.split("_")[1].split(".")[0]
            games.append([g,name,desc])
    return games

def game_list():
    print ("Current adventures available:")
    for g in GAMES:
        print("{0}:\t\"{1}\"".format(g[1],g[2]))
            
def game_load(game_info):
    game = {}
    player = {}
    page = ""
    #print("*** GAME LOAD loading game ",end="")
    #print(game_info,end="")
    #print(game_info[0].name)
    print("Loading game {0}...".format(game_info[1].capitalize()))
    try:
        if os.path.isfile(game_info[0]): # if file exists
            # open file and load
            with open(game_info[0]) as f:
                game = json.load(f)
                #print("TODO: implement game state loading in game_load()")
                player = {"name":"player","inventory":{}}
                page = "start"
                #print("*** GAME LOAD loaded game: ",end="")
                #print(game)
    except FileNotFoundError:
        pass
    return game, player, page

def use_consequence(game, player, page, item, position, success, c1, c2, locked=0):
    if success:
        tag = "use"
    else: # not success
        tag = "usen't"
    if c2 in item["tags"][tag]:
        if type(item["tags"][tag][c2]) is list and len(item["tags"][tag][c2])>=2:
            print(item["tags"][tag][c2][locked][0])
            if item["tags"][tag][c2][locked][1] == "delete":
                if position == "inventory":
                    depth_search_pop(player["inventory"], c1)
                else: # position is game
                    depth_search_pop(game["pages"][page]["props"], c1)
    return

def use(game, player, page, c1, c2):
    # if use is applicable (inv to room, inv to inv, room to room, room to inv)
    item = depth_search(player["inventory"], c1)
    if item:   # if the player has the applying item
        item2 = depth_search(game["pages"][page]["props"], c2)
        if item2: # if the receiving prop is in the room
            if "locked" in item["tags"] and item["tags"]["locked"] and "restricted" in item["tags"] and item["tags"]["restricted"]: # is locked and restricted
                if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                    if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                        locked = 1
                    else:
                        locked = 0
                    use_consequence(game, player, page, item, "inventory", False, c1, c2, locked)
                else:
                    print("Your {0} doesn't work unless you {1} it first".format(c1,item["tags"]["restricted"]))
            else: # is unlocked or unrestricted
                if "key" in item["tags"] and "lock" in item2["tags"] and item["tags"]["key"] == item2["tags"]["lock"]: # if lock-and-key combo match, change "locked" status
                    # inv to room
                    if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                        locked = 0
                    else: # else unlocked
                        locked = 1
                    depth_search_put(game["pages"][page]["props"], c2, "locked", locked)
                    if "use" in item["tags"] and c2 in item["tags"]["use"]:
                        use_consequence(game, player, page, item, "inventory", True, c1, c2, locked)
                    else:
                        print("It worked!")
                        look(game, page, player, ["look",c2])
                else:
                    if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                        if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                            locked = 1
                        else:
                            locked = 0
                        use_consequence(game, player, page, item, "inventory", False, c1, c2, locked)
                    else:
                        print("There's no reaction when you use your {0} on the {1}.".format(c1,c2))
        else: # either the player has the receiving item or it doesn't exist
            item2 = depth_search(player["inventory"], c2)
            if item2: #if in player inv
                if "locked" in item["tags"] and item["tags"]["locked"] and "restricted" in item["tags"] and item["tags"]["restricted"]: # is locked and restricted
                    if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                        if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                            locked = 1
                        else:
                            locked = 0
                        use_consequence(game, player, page, item, "inventory", False, c1, c2, locked)
                    else:
                        print("Your {0} doesn't work unless you {1} it first".format(c1,item["tags"]["restricted"]))
                else: # is unlocked or unrestricted
                    if "key" in item["tags"] and "lock" in item2["tags"] and item["tags"]["key"] == item2["tags"]["lock"]: # if lock-and-key combo match, change "locked" status
                        # inv to inv
                        if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                            locked = 0
                        else:
                            locked = 1
                        depth_search_put(player["inventory"], c2, "locked", locked)
                        if "use" in item["tags"] and c2 in item["tags"]["use"]:
                            use_consequence(game, player, page, item, "inventory", True, c1, c2, locked)
                        else:
                            print("It worked!")
                            look(game, page, player, ["look",c2])
                    else:
                        if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                            if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                                locked = 1
                            else:
                                locked = 0
                            use_consequence(game, player, page, item, "inventory", False, c1, c2, locked)
                        else:
                            print("There's no reaction when you use your {0} on your {1}.".format(c1,c2))
            else:# item2 not found after item1 in inv
                print("You can't find a {0} to use your {1} on".format(c2,c1))
    else: # check in room        
        item = depth_search(game["pages"][page]["props"], c1)
        if item: # if the applying prop is in the room
            item2 = depth_search(game["pages"][page]["props"], c2)
            if item2: # if the receiving prop is in the room
                if "locked" in item["tags"] and item["tags"]["locked"] and "restricted" in item["tags"] and item["tags"]["restricted"]: # is locked and restricted
                    if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                        if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                            locked = 1
                        else:
                            locked = 0
                        use_consequence(game, player, page, item, "game", False, c1, c2, locked)
                    else:
                        print("The {0} doesn't work unless you {1} it first".format(c1,item["tags"]["restricted"]))
                else: # is unlocked or unrestricted
                    if "key" in item["tags"] and "lock" in item2["tags"] and item["tags"]["key"] == item2["tags"]["lock"]: # if lock-and-key combo match, change "locked" status
                        # room to room
                        if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                            locked = 0
                        else: # else unlocked
                            locked = 1
                        depth_search_put(game["pages"][page]["props"], c2, "locked", locked)
                        if "use" in item["tags"] and c2 in item["tags"]["use"]:
                            use_consequence(game, player, page, item, "game", True, c1, c2, locked)
                        else:
                            print("It worked!")
                            look(game, page, player, ["look",c2])
                    else:
                        if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                            if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                                locked = 1
                            else:
                                locked = 0
                            use_consequence(game, player, page, item, "game", False, c1, c2, locked)
                        else:
                            print("There's no reaction when you try to use the {0} on the {1}".format(c1,c2))
            else: # either the player has the receiving item or it doesn't exist
                item2 = depth_search(player["inventory"], c2)
                if item2: # if the player has the receiving item
                    if "locked" in item["tags"] and item["tags"]["locked"] and "restricted" in item["tags"] and item["tags"]["restricted"]: # is locked and restricted
                        if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                            if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                                locked = 1
                            else:
                                locked = 0
                            use_consequence(game, player, page, item, "game", False, c1, c2, locked)
                        else:
                            print("The {0} doesn't work unless you {1} it first".format(c1,item["tags"]["restricted"]))
                    else: # is unlocked or unrestricted
                        if "key" in item["tags"] and "lock" in item2["tags"] and item["tags"]["key"] == item2["tags"]["lock"]: # if applicable
                            # room to inv
                            if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                                locked = 0
                            else: # else unlocked
                                locked = 1
                            depth_search_put(player["inventory"], c2, "locked", locked)
                            if "use" in item["tags"] and c2 in item["tags"]["use"]:
                                use_consequence(game, player, page, item, "game", True, c1, c2, locked)
                            else:
                                print("It worked!")
                                look(game, page, player, ["look",c2])
                        else:
                            if "usen't" in item["tags"] and c2 in item["tags"]["usen't"]:
                                if "locked" in item2["tags"] and item2["tags"]["locked"]: # if locked
                                    locked = 1
                                else:
                                    locked = 0
                                use_consequence(game, player, page, item, "game", False, c1, c2, locked)
                            else:
                                print("There's no reaction when you use the {0} on your {1}".format(c1,c2))
                else: #item2 not found after item1 in room
                    print("You can't find a {0} to use the {1} on".format(c2,c1))
        else: # item1 not found 
            print("You can't find a {0}".format(c1))

def game_save(player):
    print("Saved! (... he lied. (TODO))")

def game_run(game_info):
    game, player, page = game_load(game_info)
    if not game:
        print("ERROR LOADING GAME. ABORTING ATTEMPT")
        return -1
    print("\nWelcome to "+game["description"]+"!")

# ~~~~~~~~ Main Game Loop ~~~~~~~~
    command = "look".split(" ") # Give a room description right on startup
    while(True):
        # input is at the bottom of the loop to allow for showing the room's description as the first command
        if (command[0] == "quit" or command[0] == "exit"):      # QUIT
            break
        elif (command[0] == "help"):        # HELP
            for c in COMMANDS:
                print("\""+c["command"]+"\": "+c["description"])
        elif (command[0] == "db"):        # DEBUG
            print("*** DEBUG     entire player: ",end="")
            print(player)
            print("*** DEBUG     entire page: ",end="")
            print(game["pages"][page])
#        elif (command[0] == "save"):        # SAVE
#            if (game_save(player)):
#                pass   #print("Saved!")
        elif (command[0] == "go" or command[0] == "move"):      # MOVE
            if len(command) >= 2: # has a requested direction
                destination = ""
                reason = ""
                for e in game["pages"][page]["exits"]:
                    if command[1] == e:
                        if type(game["pages"][page]["exits"][e]) is list: # if exit is conditional. ["destination",{"item":{"key":"value"}},"reason"]
                            metConditions = True
                            for c in game["pages"][page]["exits"][e][1]:# make sure every prop has every condition met
                                item = depth_search(game["pages"][page]["props"], c)
                                if not item: 
                                    item = depth_search(player["inventory"], c) # check inv next
                                if item: # object must exist
                                    for t in game["pages"][page]["exits"][e][1][c]: 
                                        if game["pages"][page]["exits"][e][1][c][t] != item["tags"][t]:# if tag does not match
                                            metConditions = False
                                            break
                                else: # item not found
                                    metConditions = False
                            if metConditions:
                                destination = game["pages"][page]["exits"][e][0]
                                break
                            else: # if doesn't meet requirements, display error message
                                reason = game["pages"][page]["exits"][e][2]
                        else: #unconditional
                            destination = game["pages"][page]["exits"][e]
                if destination:
                    page = destination
                    print("You move {0}ward. {1}".format(command[1],describe(game, page, player)))
                else:
                    print("That direction is not traversable. {0}".format(reason))
            else:
                print("Invalid argument. Useage: \"go/move [destination]\"")
        elif (command[0] == "look"):        # LOOK
            look(game, page, player, command)
        elif (command[0] == "take"):        # TAKE
            if len(command) >= 2:
                foundItem = depth_search(game["pages"][page]["props"], command[1])
                if foundItem:
                    if "takeable" in foundItem["tags"] and foundItem["tags"]["takeable"]:
                        player["inventory"][command[1]] = depth_search_pop(game["pages"][page]["props"], command[1])
                        print("You take the {0}. \"{1}\"".format(command[1],describe(game, page, player, player["inventory"][command[1]])))
                    else:
                        print("The {0} is not takeable".format(command[1]))
                else:
                    foundItem = depth_search(player["inventory"], command[1])
                    if foundItem:
                        if "takeable" in foundItem["tags"] and foundItem["tags"]["takeable"]:
                            player["inventory"][command[1]] = depth_search_pop(player["inventory"], command[1])
                            print("You take the {0}. \"{1}\"".format(command[1],describe(game, page, player, player["inventory"][command[1]])))
                    else:
                        print("There's not a {0} here for you to take.".format(command[1]))
            else:
                print("Invalid argument. Useage: \"take [item]\"")
        elif (command[0] == "use"):        # USE    Applies one item to another and swaps the "locked" tag. Order matters and if the applying item is restricted it must be unlocked to use.
            if len(command) >= 3:
                use(game, player, page, command[1], command[2])
            else:
                print("Invalid argument. Useage: \"use [item1] [item2]\"")
        elif (command[0] == "inventory" or command[0] == "inv"):        # INVENTORY
            print(display_inventory(game, page, player, player["inventory"]))
        else:
            print("Unknown command. Type \"help\" for a list of commands")
        if "finale" in game["pages"][page] and game["pages"][page]["finale"]: # Won! congrats
            return 0
        command = input("\n   > ").lower().split(" ")
    return 0


# ~~~~~~~~ Wrapper Loop ~~~~~~~~
pathway = "adventures/"
GAMES = game_query(pathway)
while(True):
    # prompt for game
    game_list()
    title = input("Which adventure would you like to play? (\"quit\" or \"exit\" to quit) ").lower()
    if title == "quit" or title == "exit":
        break
    # run game
    success = 1
    for g in GAMES:
        if title == g[1].lower():
            #print("*** MAIN loading game ",end="")
            #print(g,end="")
            #print(" at pathway ",end="")
            #print(pathway,end="")
            success = game_run(g)
            break
    if success == 1:
        print("Game not found. ",end="")
    elif success < 0:
        print("Error loading game. ",end="")
    else:
        print("Hope you enjoyed {0}!\n\n".format(title),end="")
print("Thanks for playing!")
