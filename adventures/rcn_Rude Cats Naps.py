{   "title" : "rcn",
    "description": "Rude Cats Naps: A sleepy adventure",
    "pages" : {
        "TEMPLATE":{"description":["WELCOME MESSAGE",{}],
                 "props":{
                     "ITEM":{"description":["TEXT{ITEM}",{"TEXT":[["",""],["",""]]}],"tags":{}}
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
                 "exits":{"in":["living",{"lock":{"locked":0}},"The door is locked."],
                          "door":["living",{"lock":{"locked":0}},"The door is locked."],
                          "house":["living",{"lock":{"locked":0}},"The door is locked."]
                     }},
        "living":{"description":["The cozy living room in your home. Your decorations are prominent on the shelves and your favorite entertainment adorns a display on the wall.{recliner} There's a hallway to the kitchen and bedroom, as well as a staircase to the upper level.",{"recliner":[[" Your fluffy recliner beckons from the corner, but your cat has occupied it entirely.",""],["",""]]}],
                    "props":{
                        "recliner":{"description":["recliner desu. {cat}",{"cat":[["","Your cat Pipsi is splayed out comfortably. No way you'll kick her off; looks like no recliner for now."],["",""]]}],"tags":{}},
                        "cat":{"description":["cat",{}],"tags":{"locked":1}}
                     },
                    "exits":{"door":"start",
                           "out":"start",
                             "hall":"hallway",
                             "hallway":"hallway",
                             "secretwin":"rest",
                             "recliner":["rest",{"cat":{"locked":0}},"Your cat is on the cushions. There's not enough room for you both."]
                     }},
        "hallway":{"description":["hallway desu. ",{}],
                 "props":{
                     },
                    "exits":{"living":"living",
                        "livingroom":"living",
                        "living room":"living"
                     }},
        "rest":{"description":["You collapse onto the soft surface and easily find a comfortable position. Pipsi hops onto your chest and begins to purr as you quickly drift off to sleep. All is right in the world.",{}],
                 "props":{
                     },
                "exits":{
                     },
                "finale":1}
    }
}
