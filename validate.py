# ~~~~~~~~~~ Validates formatting of adventure files ~~~~~~~~~~ 

import os, json

def game_query(pathway):
    games = []
    for g in os.scandir(pathway):
        if g.is_file():
            name = g.name.split("_")[0]
            desc = g.name.split("_")[1].split(".")[0]
            games.append([g,name,desc])
    return games

def game_list(games):
    print ("Current adventures available:")
    for g in games:
        print("{0}:\t\"{1}\"".format(g[1],g[2]))
            
def game_load(gameInfo):
    game = {}
    print("Loading game {0}...".format(gameInfo[1].capitalize()))
    try:
        # open file and load
        with open(gameInfo[0]) as f:
            game = json.load(f)
    except FileNotFoundError:
        print("File not found")
    except json.decoder.JSONDecodeError as e:
        print("Invalid JSON. Fix this, then validate again: {0}".format(e))
    return game
def bad(tag1, tag2, expected):
    print("Tag {0} not found in {1}. Expected format: {2}".format(tag1, tag2, expected))
    return


def game_validate(gameInfo):
    game = game_load(gameInfo)
    if game:
        print("Validating adventure...")
        tags = [
            ["tag","description",[],""],
            ["type","dict",["description",1],""]
        ]
        for t in tags:
            if t[0] == "tag":
                pass
                if t[0] not in game:
                    bad("tag","","")
    else: # game did not exist
        print("Error loading game")
        return -1
    return

pathway = "adventures/"
GAMES = game_query(pathway)
while(True):
    # prompt for game
    game_list(GAMES)
    success = 1
    title = input("Which adventure would you like to validate? (\"quit\" or \"q\" or \"exit\" to quit) ").lower()
    if title == "quit" or title == "q" or title == "exit":
        break
    # validate game
    for g in GAMES:
        if title == g[1].lower():
            #print("*** MAIN loading game ",end="")
            #print(g,end="")
            #print(" at pathway ",end="")
            #print(pathway,end="")
            success = game_validate(g)
            break
    if success == 1:
        print("Game not found. ",end="")
    elif success < 0:
        print("Error loading game. ",end="")
print("Good luck!")
