# A tool to make adventures. Used to create pages, exits, items, descriptions, etc.
import os
import json

# ~~~~~~~~ Declaration of Constants ~~~~~~~~

GAMES = []	# list of games, each as their own list: ["path/to/game", "gameID", "Description of game"]
COMMANDS = [
	{"command":"add","description":"Generates a template for a page, exit, prop, or attribute. Useage: \"add [page|exit|prop|attr] [pageID|exitTYPE|propID|attrTYPE]\""},
	#{"command":"edit","description":"Modifies attributes of a page or prop. Context dependent. If attribute does not exist, will show error message. Otherwise, will launch an editor on the existing value. Useage: \"edit <path.to.attribute>\""},
	{"command":"exit","description":"Exits the editor (see also \"quit\")"},
	{"command":"go","description":"Moves the editing location. Used to delve into the pages or props to edit text and tags. Useage: \"go [page|prop|attr] [pageID|propID|attrTYPE]\". (see also \"og\" for inverse)"},
	{"command":"help","description":"Displays all known commands or appropriate data types. Useage: \"help <attr|exit>\""},
	{"command":"list","description":"Displays either all relevant data or specified types of data at current editing location. Useage: \"list <pages|props>\""},
	#{"command":"og","description":"Moves the editing location up a step (inverse of \"go\")."},
	#{"command":"page","description":"Navigates to a page. Useage: \"page [pageID]\""},
	#{"command":"remove","description":"Deletes a page, prop, or attribute. Will ask for confirmation. Useage: \"remove [pageID|propID|attrID]\""},
	{"command":"quit","description":"Exits the editor (see also \"exit\")"},
]
ATTRIBUTES = [
	["description","A string of flavor text. Use \"{\" and \"}\" to encapsulate a modular bit of extra text. Inside of the curly braces, place a propID to have text depending if the prop is present in the room and unlocked/locked or present in the player's inventory and unlocked/locked. Example: \"A tiny item{item2}.\""],
	["tag: key",""],
	["tag: lock",""],
	["tag: locked",""],
	["tag: restricted",""],
	["tag: takeable",""],
	["tag: use",""],
	["contents",""],
	#["",""],
]
EXITS = [
	["easy",""],
	["conditional",""],
]
TEMPLATES = {
		"page":{"description":["new page",{}],"props":{},"exits":{}},
		"exit":"",
		"prop":{"description":["new prop",{}],"tags":{}},
		"attr":{
			"key":"",
			"lock":"",
			"locked":"",
			"restricted":1,
			"takeable":0,
			"use":{},
			"usen't":{},
			"contents":{},
		},
}
EDITOR = os.environ.get("EDITOR", "vim")

# ~~~~~~~~ Declaration of Functions ~~~~~~~~

def game_query(pathway):	# find games with filename like "name_desc"
	games = []
	for g in os.scandir(pathway):
		if g.is_file():
			if "_" in g.name:
				name = g.name.split("_")[0]
				desc = g.name.split("_")[1].split(".")[0]
			else:
				name = g.name
				desc = ""
			games.append([g,name,desc])
	return games

def game_list():
	print ("Current adventures available:")
	for g in GAMES:
		print("{0}:\t\"{1}\"".format(g[1],g[2]))

def game_load(gamePath):
	print("Loading adventure...")
	game = {}
	try:
		if os.path.isfile(gamePath): # if file exists
			# open file and load
			with open(gamePath) as f:
				game = json.load(f)
	except FileNotFoundError:
		pass
	return game

def game_save():
	print(" TODO (NOT SAVED)")

def list_pages(game):
	print("Pages in this adventure:")
	for p in game["pages"]:
		print(p)

def snapshot(game, position):
	locality = game
	for p in position:
		if p[0] == "page":
			locality = locality["pages"][p[1]]
		elif p[0] == "prop":
			locality = locality["props"][p[1]]
		elif p[0] == "attr":
			if p[1] in locality:
				locality = locality[p[1]]
			elif p[1] in locality["tags"]:
				locality = locality["tags"][p[1]]
	return locality

def navigate(game, position, locality, category, target):
	if category == "page":
		if target in game["pages"]:
			position = [["page",target]]
		else:
			print("No page {0} found.".format(command[1]))
	elif category == "prop":
		if target in locality["props"]:
			position.append(["prop",target])
	elif category == "attr":
		if target in locality:
			position.append(["attr",target])
	else:
		print("Invalid arguments. Useage: \"go <page|prop|attr> <pageID|propID|attrID>\"")
	return position

def list_everything(game, position, locality, command):
	if len(command) >= 2:
		if command[1] == "pages":
			print("Pages in this adventure:")
			for p in game["pages"]:
				print("\t", end="")
				print(p)
		elif command[1] == "props":
			if len(position) > 0:
				print("Props in this page:")
				for p in game["pages"][position[0][1]]["props"]:
					print("\t", end="")
					print(p)
			else:
				print("No props at root level.")
		else:
			print("Invalid arguments. Useage: \"list <pages|props>\"")
	else:	# no arguments; list local attributes
		loc = "(root)"
		for p in position:
			loc += "." + p[1]
		print("Local attributes at {0}:".format(loc))
		for a in locality:
			print("\t", end="")
			print(a)

#def edit_text(text):
#	with tempfile.NamedTemporaryFile(suffix=".tmp", delete=False) as tf:
#		tf.write(bytes(text, "utf-8"))		# places text into temp file
#		tf.flush()							# flushes buffer to ensure text got placed
#		subprocess.run([EDITOR, tf.name])	# opens default text editor
#		tf.seek(0)							# seeks to start of file (after it has been edited)
#		result = tf.read().decode("utf-8")	# saves newly edited text
#		tf.close()							# closes temp file so it can be deleted
#		os.unlink(tf.name)					# unlinks temp file for os to clean up
#	return result

def game_edit(gamePath):    # Main editing command loop
	game = game_load(gamePath)
	if not game:
		return 0
	else:
		print("Starting editor...\n")
	position = []	# a list of lists for finding the current editing location. Empty means root level. Each index has the form of ["type", "id"]
	locality = snapshot(game, position)	# a copy of the editing position used for quick data lookup. Any changes should be made to the original game variable instead
	saved = True	# flag that gets turned to False when any changes are made and restored when saving
	command = "list pages".split(" ")
	while(True):
		# input is at the bottom of the loop to allow for listing the pages as the first command
		if command[0] == "exitforce" or command[0] == "quitforce":
			break
		elif command[0] == "exit" or command[0] == "quit":
			if saved:
				break
			else:
				print("Adventure has not been saved. To force exit, run \"exitforce\" or \"quitforce\".")
		elif command[0] == "help":
			for c in COMMANDS:
				print("\""+c["command"]+"\": "+c["description"])
		elif command[0] == "list":
			list_everything(game, position, locality, command)
		elif command[0] == "go":
			if len(command) < 3:
				print("Invalid arguments. Useage: \"go <page|prop|attr> <pageID|propID|attrID>\"")
			else:
				position = navigate(game, position, locality, command[1], command[2])
				locality = snapshot(game, position)
				list_everything(game, position, locality, ["list"])
		elif command[0] == "add":
			if len(command) >= 3:
				if command[1] in ["page","exit","prop","attr"]:
					if command[1] == "page":
						game["pages"][command[2]] = TEMPLATES["page"]
						print("Page {0} added.".format(command[2]))
					elif command[1] == "exit":
						breakpoint()
						if len(position) >= 1:
							game["pages"][position[0][1]]["exits"] = TEMPLATES["exit"]
							print("Exit {0} added.".format(command[2]))
						else:
							print("Error adding exit. Must be within a page first.")
					elif command[1] == "prop":
						if len(position) >= 1:
							breakpoint()
							game["pages"][position[0][1]]["props"][command[2]] = TEMPLATES["prop"]
							print("Prop {0} added.".format(command[2]))
						else:
							print("Error adding prop. Must be within a page first.")
					elif command[1] == "attr":
						if len(position) >= 3:
							if position[1][0] == "prop":
								game["pages"][position[0][1]]["props"][position[1][1]] = TEMPLATES["prop"]
								print("Attribute {0} added to prop.".format(command[2]))
							else:
								print("Adding an attr here is not implemented yet (TODO). Must be in a prop.")
						else:
							print("Error adding prop. Must be within a page first.")
				else:
					print("Invalid arguments. Useage: \"add [page|exit|prop|attr] [pageID|exitTYPE|propID|attrTYPE]\"")
			else:
				print("Useage: \"add [page|exit|prop|attr] [pageID|exitTYPE|propID|attrTYPE]\"")
		#elif command[0] == "edit":
			#if position[-1][0] == "description":
				#edit_text(locality)
		#elif command[0] == "":
		else:
			print("Unknown command. Type \"help\" for a list of commands.")
		command = input("\n   > ").lower().split(" ")
	return 1




# ~~~~~~~~ Wrapper Loop ~~~~~~~~

pathway = "adventures/"
GAMES = game_query(pathway)	# list of games in format ["path","name","desc"]
success = 0		# Negatives are error, positives are success, 0 is incomplete
while(success <= 0):
	# prompt for game
	game_list()
	title = input("Which adventure would you like to edit? (\"quit\" or \"exit\" to quit) ").lower()
	if title == "quit" or title == "exit":
		break
	# run game editor
	success = 0	# default case is Game Not Found
	for g in GAMES:
		if title == g[1].lower():
			success = game_edit(g[0])
			break
	if success == 0:
		print("Game {0} not found.".format(title))
	elif success < 0:
		print("Error loading game.")
	else:
		print("Hope you enjoyed {0}! Thanks for building!\n".format(title))
