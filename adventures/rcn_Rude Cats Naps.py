{   "title" : "rcn",
    "description": "Rude Cats Naps: A sleepy adventure",
    "pages" : {
        "TEMPLATE":{"description":["WELCOME MESSAGE",{}],
            "props":{
                "ITEM":{"description":["TEXT{ITEM}",{"ITEM":[["",""],["",""]]}],"tags":{}}
            },
            "exits":{"ELSEWHERE":["DESTINATION",{"ITEMorPROP":{"KEY":"VALUE"}},"REASON"]
            }},
        "start":{"description":["You finally arrive home after a gruelling day at work and you're ready to rest.{lock}",{"lock":[[" Your recliner awaits."," Your front door is the only thing keeping you from your sweet recliner. However, it's locked."],["",""]]}],
             "props":{
                 "lock":{"description":["Home security.{lock}{key}",{"lock":[[" It's unlocked."," It's locked."],["",""]],"key":[[" You always keep the key under the rug.",""],[" You have the key for it.",""]]}],"tags":{"locked":1,"lock":"frontlock"}},
                 "door":{"description":["A beautiful green door. You painted it last summer.{lock}",{"lock":[[" It's unlocked."," It's locked."],["",""]]}],"tags":{}},
                 "key":{"description":["The key to your front door.{lock}",{"lock":[[" You can engage the lock again if you want, but think of the recliner!"," Use it on the lock for entry."],["",""]]}],"tags":{"takeable":1,"key":"frontlock"}},
                 "rug":{"description":["Your front rug.{key}",{"key":[[" The front door key is under it.",""],[" Usually where you keep your key.",""]]}],"tags":{}}
                 },
             "exits":{
                 "in":["living",{"lock":{"locked":0}},"The door is locked."],
                 "door":["living",{"lock":{"locked":0}},"The door is locked."],
                 "house":["living",{"lock":{"locked":0}},"The door is locked."]
                     }},
        "living":{"description":["The cozy living room in your home. Your decorations are prominent on the shelves and your favorite entertainment adorns a display on the wall.{recliner} There's a hallway to the kitchen and bedroom, as well as a staircase to the upper level loft.",{"recliner":[[" Your fluffy recliner beckons from the corner, but your cat has occupied it entirely.",""],["",""]]}],
                "props":{
                    "recliner":{"description":["recliner desu. {cat}",{"cat":[["","Your cat Pipsi is splayed out comfortably. No way you'll kick her off; looks like no recliner for now."],["",""]]}],"tags":{}},
                    "cat":{"description":["cat",{}],"tags":{"locked":1}}
                 },
                "exits":{
                    "door":"start",
                    "out":"start",
                    "hall":"hallway",
                    "hallway":"hallway",
                    "secretwin":"rest",
                    "recliner":["rest",{"cat":{"locked":0}},"Your cat is on the cushions. There's not enough room for you both."],
                    "up":"upstairs",
                    "stairs":"upstairs",
                    "loft":"upstairs",
                    "upstairs":"upstairs"
                 }},
        "hallway":{"description":["hallway desu. ",{}],
                 "props":{
                     },
                    "exits":{"living":"living",
                        "livingroom":"living",
                        "bed":"bedroom",
                        "bedroom":"bedroom",
                        "kitchen":"kitchen"
                     }},
        "bedroom":{"description":["WELCOME MESSAGE",{}],
            "props":{
                "ITEM":{"description":["TEXT{ITEM}",{"TEXT":[["",""],["",""]]}],"tags":{}}
                },
                "exits":{
                    "hall":"hallway",
                    "hallway":"hallway"
                }},
        "laundry":{"description":["WELCOME MESSAGE",{}],
            "props":{
                "treat":{"description":["TEXT{ITEM}",{"ITEM":[["",""],["",""]]}],"tags":{}}
            },
            "exits":{
                "hall":"hallway",
                "hallway":"hallway"
            }},
        "kitchen":{"description":["WELCOME MESSAGE",{}],
            "props":{
                "sink":{"description":["Sink{ITEM}",{"TEXT":[["",""],["",""]]}],"tags":{}}
                },
                "exits":{
                    "hall":"hallway",
                    "hallway":"hallway"
                }},
        "upstairs":{"description":["The loft. It's a nice place to hang out and look down upon the peasants in the living room below.{cot}{cat}",{"cot":[[" You have a nice cot up here for those relaxing times.",""],["",""]], "cat":[[" Pipsi has moved over to make room for you."," Inexplicably, Pipsi is also resting here."],["",""]]}],
            "props":{
                "cot":{"description":["TEXT{ITEM}",{"ITEM":[["",""],["",""]]}],"tags":{}},
                "cat":{"description":["cat",{}],"tags":{"locked":1}}
            },
            "exits":{
                "down":"living",
                "downstairs":"living",
                "stairs":"living",
                "storage":"storage",
                "storageroom":"storage"
            }},
        "storage":{"description":["WELCOME MESSAGE",{}],
            "props":{
                },
                "exits":{
                    "out":"upstairs",
                    "upstairs":"upstairs",
                    "closet":"closet"
                }},
        "closet":{"description":["WELCOME MESSAGE",{}],
            "props":{
                "supertreat":{"description":["Pipsi's ultimate desire: salmon-a-la-goop.{supertreat} ",{"supertreat":[[""," This could be the thing to get her attention and make some space, but it will need some preparation."],[" It's ready to dig in. Pipsi is going to go wild for it."," Requires rehydration into a fishy paste."]]}],"tags":{"takeable":1, "locked":1}}
                },
                "exits":{
                    "out":"storage",
                    "storage":"storage"
                }},
        "rest":{"description":["You collapse onto the soft surface and easily find a comfortable position. Pipsi hops onto your chest and begins to purr as you quickly drift off to sleep. All is right in the world.",{}],
            "props":{},
            "exits":{},
            "finale":1}
    }
}
