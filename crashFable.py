game = {
  "story": "Crash Fable",
  "startnode": "1",
  "passages": [
    {
      "name": "Title Screen",
      "tags": "notext",
      "pid": "1",
      "text": "____________________________________  __\n__  ____/__  __ \\__    |_  ___/__  / / /\n_  /    __  /_/ /_  /| |____ \\__  /_/ / \n/ /___  _  _, _/_  ___ |___/ /_  __  /  \n\\____/  /_/ |_| /_/  |_/____/ /_/ /_/   \n ________        __       __         \n|_   __  |      [  |     [  |        \n  | |_ \\_|,--.   | |.--.  | | .---.  \n  |  _|  `'_\\ :  | '/'`\\ \\| |/ /__\\\\ \n _| |_   // | |, |  \\__/ || || \\__., \n|_____|  \\'-;__/[__;.__.'[___]'.__.' \n                                     \n                                    \n\n[[Start->Intro]]\n[[Help->Help]]",
      "links": [
        {
          "original": "[[Start->Intro]]",
          "label": "Start",
          "newPassage": "Intro",
          "pid": "3",
          "selection": "1"
        },
        {
          "original": "[[Help->Help]]",
          "label": "Help",
          "newPassage": "Help",
          "pid": "156",
          "selection": "2"
        }
      ],
      "cleanText": "____________________________________  __\n__  ____/__  __ \\__    |_  ___/__  / / /\n_  /    __  /_/ /_  /| |____ \\__  /_/ / \n/ /___  _  _, _/_  ___ |___/ /_  __  /  \n\\____/  /_/ |_| /_/  |_/____/ /_/ /_/   \n ________        __       __         \n|_   __  |      [  |     [  |        \n  | |_ \\_|,--.   | |.--.  | | .---.  \n  |  _|  `'_\\ :  | '/'`\\ \\| |/ /__\\\\ \n _| |_   // | |, |  \\__/ || || \\__., \n|_____|  \\'-;__/[__;.__.'[___]'.__.'"
    },
    {
      "name": "Fruma Stede",
	  "respawn": "1",
      "tags": "area",
      "pid": "2",
      "text": "You are at Fruma Stede, your tribe's camp. It is protected by a cliff hanging above pertruding from the west. To the north lies the tribe's food storage. The tribe is protected by stone walls at the south. A lake is far to the east.\n\n[[North->Food Storage]]\n[[East->Field of Bushes]]\n[[South->Stone Wall]]\n[[West->BCliffwall]]\n[[Up->BLand]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Food Storage]]",
          "label": "North",
          "newPassage": "Food Storage",
          "pid": "6",
          "selection": "1"
        },
        {
          "original": "[[East->Field of Bushes]]",
          "label": "East",
          "newPassage": "Field of Bushes",
          "pid": "5",
          "selection": "2"
        },
        {
          "original": "[[South->Stone Wall]]",
          "label": "South",
          "newPassage": "Stone Wall",
          "pid": "8",
          "selection": "3"
        },
        {
          "original": "[[West->BCliffwall]]",
          "label": "West",
          "newPassage": "BCliffwall",
          "pid": "162",
          "selection": "4"
        },
        {
          "original": "[[Up->BLand]]",
          "label": "Up",
          "newPassage": "BLand",
          "pid": "161",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You are at Fruma Stede, your tribe's camp. It is protected by a cliff hanging above pertruding from the west. To the north lies the tribe's food storage. The tribe is protected by stone walls at the south. A lake is far to the east."
    },
    {
      "name": "Intro",
      "tags": "notext",
      "pid": "3",
      "text": "This is a tale about the past, a tale as old as time... \nIt is a tale before civilization began, back when giants roamed the land.\nUntold to you, humanity lived beneath them while hiding in the ground.\nThis is a tale never told before covered up by a vain lie.\n\n[[Continue->Intro 2]]",
      "links": [
        {
          "original": "[[Continue->Intro 2]]",
          "label": "Continue",
          "newPassage": "Intro 2",
          "pid": "155",
          "selection": "1"
        }
      ],
      "cleanText": "This is a tale about the past, a tale as old as time... \nIt is a tale before civilization began, back when giants roamed the land.\nUntold to you, humanity lived beneath them while hiding in the ground.\nThis is a tale never told before covered up by a vain lie."
    },
    {
      "name": "Top of Cliff",
      "takeItem":"Sturdy Stick",
      "tags": "area",
      "pid": "4",
      "text": "You are the top of the cliff hanging above Fruma Stede. A single tree with sturdy, low hanging branches is centered here. The rockwall is to the west.\n\n\n[[North->BFall]]\n[[East->BFall]]\n[[South->BFall]]\n[[West->Rockwall Climb]]\n[[Up->BAir]]\n[[Down->BFall]]",
      "links": [
        {
          "original": "[[North->BFall]]",
          "label": "North",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "1"
        },
        {
          "original": "[[East->BFall]]",
          "label": "East",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "2"
        },
        {
          "original": "[[South->BFall]]",
          "label": "South",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "3"
        },
        {
          "original": "[[West->Rockwall Climb]]",
          "label": "West",
          "newPassage": "Rockwall Climb",
          "pid": "12",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFall]]",
          "label": "Down",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "6"
        }
      ],
      "cleanText": "You are the top of the cliff hanging above Fruma Stede. A single tree with sturdy, low hanging branches is centered here. The rockwall is to the west."
    },
    {
      "name": "Field of Bushes",
      "takeItem":"Berries",
      "tags": "area",
      "pid": "5",
      "text": "A field of bushes. The bushes produce delicious berries enioyed by hunters. A bed of flowers lie south. A lake is far to the east.\n\n\n[[North->BForest]] \n[[East->Lakeside Shore]]\n[[South->Flower Fields]] \n[[West->Fruma Stede]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BForest]]",
          "label": "North",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "1"
        },
        {
          "original": "[[East->Lakeside Shore]]",
          "label": "East",
          "newPassage": "Lakeside Shore",
          "pid": "7",
          "selection": "2"
        },
        {
          "original": "[[South->Flower Fields]]",
          "label": "South",
          "newPassage": "Flower Fields",
          "pid": "19",
          "selection": "3"
        },
        {
          "original": "[[West->Fruma Stede]]",
          "label": "West",
          "newPassage": "Fruma Stede",
          "pid": "2",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A field of bushes. The bushes produce delicious berries enioyed by hunters. A bed of flowers lie south. A lake is far to the east."
    },
    {
      "name": "Food Storage",
	  "score": 10,
      "tags": "area",
      "pid": "6",
      "text": "A small cave in the cliffside that hunters store their food. Fruma Stede's camp is south of here.\n\n[[North->BCavewall]] \n[[East->BCavewall]] \n[[South->Fruma Stede]] \n[[West->BCavewall]] \n[[Up->BCeiling]] \n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BCavewall]]",
          "label": "North",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "1"
        },
        {
          "original": "[[East->BCavewall]]",
          "label": "East",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "2"
        },
        {
          "original": "[[South->Fruma Stede]]",
          "label": "South",
          "newPassage": "Fruma Stede",
          "pid": "2",
          "selection": "3"
        },
        {
          "original": "[[West->BCavewall]]",
          "label": "West",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "4"
        },
        {
          "original": "[[Up->BCeiling]]",
          "label": "Up",
          "newPassage": "BCeiling",
          "pid": "160",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A small cave in the cliffside that hunters store their food. Fruma Stede's camp is south of here."
    },
    {
      "name": "Lakeside Shore",
      "tags": "area",
      "pid": "7",
      "text": "You are standing on the shore of a lake. It is far across, but the other side is visible. However, it is impossible to cross without a boat. There is a field of bushes to the west, and a path to the south.\n\n[[North->BLake]] \n[[East->BLake]]\n[[South->Natural Path]] \n[[West->Field of Bushes]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BLake]]",
          "label": "North",
          "newPassage": "BLake",
          "pid": "168",
          "selection": "1"
        },
        {
          "original": "[[East->BLake]]",
          "label": "East",
          "newPassage": "BLake",
          "pid": "168",
          "selection": "2"
        },
        {
          "original": "[[South->Natural Path]]",
          "label": "South",
          "newPassage": "Natural Path",
          "pid": "20",
          "selection": "3"
        },
        {
          "original": "[[West->Field of Bushes]]",
          "label": "West",
          "newPassage": "Field of Bushes",
          "pid": "5",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You are standing on the shore of a lake. It is far across, but the other side is visible. However, it is impossible to cross without a boat. There is a field of bushes to the west, and a path to the south."
    },
    {
      "name": "Stone Wall",
      "tags": "area",
      "pid": "8",
      "text": "A natural wall made of stone that protects Fruma Stede. The land opens out to a large plains to the south. The land begins to slope at the west.\n\n[[North->Fruma Stede]] \n[[East->Flower Fields]]\n[[South->Giant Plains I]]\n[[West->Steep Slope]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Fruma Stede]]",
          "label": "North",
          "newPassage": "Fruma Stede",
          "pid": "2",
          "selection": "1"
        },
        {
          "original": "[[East->Flower Fields]]",
          "label": "East",
          "newPassage": "Flower Fields",
          "pid": "19",
          "selection": "2"
        },
        {
          "original": "[[South->Giant Plains I]]",
          "label": "South",
          "newPassage": "Giant Plains I",
          "pid": "15",
          "selection": "3"
        },
        {
          "original": "[[West->Steep Slope]]",
          "label": "West",
          "newPassage": "Steep Slope",
          "pid": "10",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A natural wall made of stone that protects Fruma Stede. The land opens out to a large plains to the south. The land begins to slope at the west."
    },
    {
      "name": "Sparse Woods",
      "combatEncounter": {
					"name":"Tall Sauros",
					"hp": 3,
					"damage": 1,
					"attacks":["ChargeL","AttackL","Block","Block"]},
      "tags": "area",
      "pid": "9",
      "text": "The sparse woods here make this location suitable for herbivorous beasts. A flat plateau is visible to the north. The land slopes back down to the east.\n\n[[North->Mid-Plateau]]\n[[East->Steep Slope]]\n[[South->BForest]]\n[[West->BForest]]\n[[Up->BTree]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Mid-Plateau]]",
          "label": "North",
          "newPassage": "Mid-Plateau",
          "pid": "11",
          "selection": "1"
        },
        {
          "original": "[[East->Steep Slope]]",
          "label": "East",
          "newPassage": "Steep Slope",
          "pid": "10",
          "selection": "2"
        },
        {
          "original": "[[South->BForest]]",
          "label": "South",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "3"
        },
        {
          "original": "[[West->BForest]]",
          "label": "West",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "4"
        },
        {
          "original": "[[Up->BTree]]",
          "label": "Up",
          "newPassage": "BTree",
          "pid": "165",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "The sparse woods here make this location suitable for herbivorous beasts. A flat plateau is visible to the north. The land slopes back down to the east."
    },
    {
      "name": "Steep Slope",
      "tags": "area",
      "pid": "10",
      "text": "The land slopes steeply westward. The cliff looms to the north.\n\n[[North->BCliffwall]] \n[[East->Stone Wall]] \n[[South->BFall]]\n[[West->Sparse Woods]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BCliffwall]]",
          "label": "North",
          "newPassage": "BCliffwall",
          "pid": "162",
          "selection": "1"
        },
        {
          "original": "[[East->Stone Wall]]",
          "label": "East",
          "newPassage": "Stone Wall",
          "pid": "8",
          "selection": "2"
        },
        {
          "original": "[[South->BFall]]",
          "label": "South",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "3"
        },
        {
          "original": "[[West->Sparse Woods]]",
          "label": "West",
          "newPassage": "Sparse Woods",
          "pid": "9",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "The land slopes steeply westward. The cliff looms to the north."
    },
    {
      "name": "Mid-Plateau",
      "tags": "area",
      "pid": "11",
      "text": "This is a peaceful flat plateau nested in harsh terrain. The plateau continue east shortly but cuts off dramatically to the west. The woods to the south are passable.\n\n[[North->BForest]]\n[[East->Rockwall Climb]]\n[[South->Sparse Woods]] \n[[West->Great Dropoff]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BForest]]",
          "label": "North",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "1"
        },
        {
          "original": "[[East->Rockwall Climb]]",
          "label": "East",
          "newPassage": "Rockwall Climb",
          "pid": "12",
          "selection": "2"
        },
        {
          "original": "[[South->Sparse Woods]]",
          "label": "South",
          "newPassage": "Sparse Woods",
          "pid": "9",
          "selection": "3"
        },
        {
          "original": "[[West->Great Dropoff]]",
          "label": "West",
          "newPassage": "Great Dropoff",
          "pid": "13",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "This is a peaceful flat plateau nested in harsh terrain. The plateau continue east shortly but cuts off dramatically to the west. The woods to the south are passable."
    },
    {
      "name": "Rockwall Climb",
      "tags": "area",
      "pid": "12",
      "text": "A large rockwall blocks your path to the east. It seems climbable, but you will need something sharp and sturdy to assist you. The plateau continues to the west.\n\n[[North->Hidden Pond]]\n[[East->Top of Cliff]]\n[[South->BFall]]\n[[West->Mid-Plateau]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Hidden Pond]]",
          "label": "North",
          "newPassage": "Hidden Pond",
          "pid": "14",
          "selection": "1"
        },
        {
          "original": "[[East->Top of Cliff]]",
          "label": "East",
          "reqItem": "Rex Fang",
          "newPassage": "Top of Cliff",
          "pid": "4",
          "selection": "2"
        },
        {
          "original": "[[South->BFall]]",
          "label": "South",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "3"
        },
        {
          "original": "[[West->Mid-Plateau]]",
          "label": "West",
          "newPassage": "Mid-Plateau",
          "pid": "11",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A large rockwall blocks your path to the east. It seems climbable, but you will need something sharp and sturdy to assist you. The plateau continues to the west."
    },
    {
      "name": "Great Dropoff",
	  "score": 10,
      "tags": "area",
      "pid": "13",
      "text": "The land comes to a sudden stop. Looking down, all that can be seen is a dramatic ravine. East will take you back to the plateau.\n\n[[North->BFall]]\n[[East->Mid-Plateau]]\n[[South->BForest]]\n[[West->BFall]]\n[[Up->BAir]]\n[[Down->BFall]]",
      "links": [
        {
          "original": "[[North->BFall]]",
          "label": "North",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "1"
        },
        {
          "original": "[[East->Mid-Plateau]]",
          "label": "East",
          "newPassage": "Mid-Plateau",
          "pid": "11",
          "selection": "2"
        },
        {
          "original": "[[South->BForest]]",
          "label": "South",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "3"
        },
        {
          "original": "[[West->BFall]]",
          "label": "West",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFall]]",
          "label": "Down",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "6"
        }
      ],
      "cleanText": "The land comes to a sudden stop. Looking down, all that can be seen is a dramatic ravine. East will take you back to the plateau."
    },
    {
      "name": "Hidden Pond",
      "takeItem":"Fish",
	  "score": 20,
      "tags": "area",
      "pid": "14",
      "text": "A very clean pond lays nestled in trees here. The water shines and fish are visible past the reflection.\n\n[[North->BForest]] \n[[East->BForest]] \n[[South->Rockwall Climb]]\n[[West->BFall]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BForest]]",
          "label": "North",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "1"
        },
        {
          "original": "[[East->BForest]]",
          "label": "East",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "2"
        },
        {
          "original": "[[South->Rockwall Climb]]",
          "label": "South",
          "newPassage": "Rockwall Climb",
          "pid": "12",
          "selection": "3"
        },
        {
          "original": "[[West->BFall]]",
          "label": "West",
          "newPassage": "BFall",
          "pid": "163",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A very clean pond lays nestled in trees here. The water shines and fish are visible past the reflection."
    },
    {
      "name": "Giant Plains I",
      "tags": "area",
      "pid": "15",
      "text": "A giant plains where giant beasts roam. The plains continue east and south, but fall to the west. The wall to the north protects Fruma Stede from the beasts.\n\n[[North->Stone Wall]]\n[[East->Giant Plains II]]\n[[South->Giant Plains III]]\n[[West->Dino Pit]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Stone Wall]]",
          "label": "North",
          "newPassage": "Stone Wall",
          "pid": "8",
          "selection": "1"
        },
        {
          "original": "[[East->Giant Plains II]]",
          "label": "East",
          "newPassage": "Giant Plains II",
          "pid": "17",
          "selection": "2"
        },
        {
          "original": "[[South->Giant Plains III]]",
          "label": "South",
          "newPassage": "Giant Plains III",
          "pid": "18",
          "selection": "3"
        },
        {
          "original": "[[West->Dino Pit]]",
          "label": "West",
          "newPassage": "Dino Pit",
          "pid": "16",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A giant plains where giant beasts roam. The plains continue east and south, but fall to the west. The wall to the north protects Fruma Stede from the beasts."
    },
    {
      "name": "Dino Pit",
      "tags": "area",
      "combatEncounter": {
					"name":"King Rex",
					"hp": 5,
          "itemDrop":"Rex Fang",
					"damage": 1,
					"attacks":["AttackR","Charge","Block"]},
      "pid": "16",
      "text": "A large pit in the ground where the most aggressive beasts fight. As the victor, they avoid you. The pit is climbable to the west.\n\n[[North->BCliffwall]] \n[[East->Giant Plains I]] \n[[West->BForest]] \n[[South->BMountain]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BCliffwall]]",
          "label": "North",
          "newPassage": "BCliffwall",
          "pid": "162",
          "selection": "1"
        },
        {
          "original": "[[East->Giant Plains I]]",
          "label": "East",
          "newPassage": "Giant Plains I",
          "pid": "15",
          "selection": "2"
        },
        {
          "original": "[[West->BForest]]",
          "label": "West",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "3"
        },
        {
          "original": "[[South->BMountain]]",
          "label": "South",
          "newPassage": "BMountain",
          "pid": "166",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A large pit in the ground where the most aggressive beasts fight. As the victor, they avoid you. The pit is climbable to the west."
    },
    {
      "name": "Giant Plains II",
      "tags": "area",
      "pid": "17",
      "text": "The plains spread wide and continue west. A steep hill blocks to the east. North lies a bed of flowers.\n\n[[North->Flower Fields]]\n[[East->BHill]]\n[[South->BMountain]] \n[[West->Giant Plains I]]\n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Flower Fields]]",
          "label": "North",
          "newPassage": "Flower Fields",
          "pid": "19",
          "selection": "1"
        },
        {
          "original": "[[East->BHill]]",
          "label": "East",
          "newPassage": "BHill",
          "pid": "167",
          "selection": "2"
        },
        {
          "original": "[[South->BMountain]]",
          "label": "South",
          "newPassage": "BMountain",
          "pid": "166",
          "selection": "3"
        },
        {
          "original": "[[West->Giant Plains I]]",
          "label": "West",
          "newPassage": "Giant Plains I",
          "pid": "15",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "The plains spread wide and continue west. A steep hill blocks to the east. North lies a bed of flowers."
    },
    {
      "name": "Giant Plains III",
      "combatEncounter": {
					"name":"Giant Raptor",
					"hp": 6,
					"damage": 1,
					"attacks":["ChargeR","Charge","ChargeL","Block"]},
      "tags": "area",
      "pid": "18",
      "text": "A continuation of the giant plains. A pack of raptors live here. The plains continue north.\n\n[[North->Giant Plains I]]\n[[East->BMountain]] \n[[South->BMountain]] \n[[West->BMountain]]",
      "links": [
        {
          "original": "[[North->Giant Plains I]]",
          "label": "North",
          "newPassage": "Giant Plains I",
          "pid": "15",
          "selection": "1"
        },
        {
          "original": "[[East->BMountain]]",
          "label": "East",
          "newPassage": "BMountain",
          "pid": "166",
          "selection": "2"
        },
        {
          "original": "[[South->BMountain]]",
          "label": "South",
          "newPassage": "BMountain",
          "pid": "166",
          "selection": "3"
        },
        {
          "original": "[[West->BMountain]]",
          "label": "West",
          "newPassage": "BMountain",
          "pid": "166",
          "selection": "4"
        }
      ],
      "cleanText": "A continuation of the giant plains. A pack of raptors live here. The plains continue north."
    },
    {
      "name": "Flower Fields",
      "tags": "area",
      "pid": "19",
      "combatEncounter": {
					"name":"Queen Bee",
					"hp": 1,
					"damage": 1,
					"attacks":["ChargeL","Block"]},
      "text": "A field of flowers and bees. The bees avoid you now that their queen is gone. A path starts here and winds east. The plains are south.\n\n[[North->Field of Bushes]]\n[[East->Natural Path]]\n[[South->Giant Plains II]]\n[[West->Stone Wall]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Field of Bushes]]",
          "label": "North",
          "newPassage": "Field of Bushes",
          "pid": "5",
          "selection": "1"
        },
        {
          "original": "[[East->Natural Path]]",
          "label": "East",
          "newPassage": "Natural Path",
          "pid": "20",
          "selection": "2"
        },
        {
          "original": "[[South->Giant Plains II]]",
          "label": "South",
          "newPassage": "Giant Plains II",
          "pid": "17",
          "selection": "3"
        },
        {
          "original": "[[West->Stone Wall]]",
          "label": "West",
          "newPassage": "Stone Wall",
          "pid": "8",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A field of flowers and bees. The bees avoid you now that their queen is gone. A path starts here and winds east. The plains are south."
    },
    {
      "name": "Natural Path",
      "tags": "area",
      "pid": "20",
      "text": "A natural path carved into the landscape winds from the western flower fields to the eastern shore. The eastern shore is currently flooded and will be difficult to pass through. The lake is visible to the north. There is a small opening in the southern hill.\n\n[[North->Lakeside Shore]] \n[[East->Flooded Shore]]\n[[South->Hillside Hole]]\n[[West->Flower Fields]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Lakeside Shore]]",
          "label": "North",
          "newPassage": "Lakeside Shore",
          "pid": "7",
          "selection": "1"
        },
        {
          "original": "[[East->Flooded Shore]]",
          "label": "East",
          "reqItem": "Sturdy Stick",
          "newPassage": "Flooded Shore",
          "pid": "24",
          "selection": "2"
        },
        {
          "original": "[[South->Hillside Hole]]",
          "label": "South",
          "newPassage": "Hillside Hole",
          "pid": "21",
          "selection": "3"
        },
        {
          "original": "[[West->Flower Fields]]",
          "label": "West",
          "newPassage": "Flower Fields",
          "pid": "19",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "A natural path carved into the landscape winds from the western flower fields to the eastern shore. The eastern shore is currently flooded and will be difficult to pass through. The lake is visible to the north. There is a small opening in the southern hill."
    },
    {
      "name": "Hillside Hole",
	  "score": 10,
      "tags": "area",
      "pid": "21",
      "text": "You enter the a hole in the hillside. An old man is sleeping on the floor. In his sleep he mutters \"rex fang... sturdy stick... greenheart wood....\". Best not to bother him. The exit is north.\n\n[[North->Natural Path]] \n[[East->BCavewall]] \n[[South->BCavewall]] \n[[West->BCavewall]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Natural Path]]",
          "label": "North",
          "newPassage": "Natural Path",
          "pid": "20",
          "selection": "1"
        },
        {
          "original": "[[East->BCavewall]]",
          "label": "East",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "2"
        },
        {
          "original": "[[South->BCavewall]]",
          "label": "South",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "3"
        },
        {
          "original": "[[West->BCavewall]]",
          "label": "West",
          "newPassage": "BCavewall",
          "pid": "157",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You enter the a hole in the hillside. An old man is sleeping on the floor. In his sleep he mutters \"rex fang... sturdy stick... greenheart wood....\". Best not to bother him. The exit is north."
    },
    {
      "name": "Riverside Shore",
      "tags": "area",
      "pid": "22",
      "text": "You are on the shore next to the river accessible from the north. A giant tree looms south. To the west is the flooded shore.\n\n[[North->River Start]]\n[[East->BForest]] \n[[South->The Great Greenheart Tree]]\n[[West->Flooded Shore]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->River Start]]",
          "label": "North",
          "newPassage": "River Start",
          "pid": "27",
          "selection": "1"
        },
        {
          "original": "[[East->BForest]]",
          "label": "East",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "2"
        },
        {
          "original": "[[South->The Great Greenheart Tree]]",
          "label": "South",
          "newPassage": "The Great Greenheart Tree",
          "pid": "23",
          "selection": "3"
        },
        {
          "original": "[[West->Flooded Shore]]",
          "label": "West",
          "newPassage": "Flooded Shore",
          "pid": "24",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You are on the shore next to the river accessible from the north. A giant tree looms south. To the west is the flooded shore."
    },
    {
      "name": "The Great Greenheart Tree",
      "takeItem":"Greenheart Wood",
      "tags": "area",
      "pid": "23",
      "text": "You arrive at the base of the Great Greenheart Tree. Its wood is easily accessible and exquisite. The river's shore is to the north.\n\n[[North->Riverside Shore]]\n[[East->BForest]] \n[[South->BForest]] \n[[West->BForest]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Riverside Shore]]",
          "label": "North",
          "newPassage": "Riverside Shore",
          "pid": "22",
          "selection": "1"
        },
        {
          "original": "[[East->BForest]]",
          "label": "East",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "2"
        },
        {
          "original": "[[South->BForest]]",
          "label": "South",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "3"
        },
        {
          "original": "[[West->BForest]]",
          "label": "West",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You arrive at the base of the Great Greenheart Tree. Its wood is easily accessible and exquisite. The river's shore is to the north."
    },
    {
      "name": "Flooded Shore",
	  "respawn": "1",
      "tags": "area",
      "pid": "24",
      "text": "You have passed through the flooded shore. The lake breaks into an accessible river to the east. The forest opens to the south.\n\n[[North->BLake]]\n[[East->Riverside Shore]] \n[[South->Forest Opening]]\n[[West->BUnneeded]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->BLake]]",
          "label": "North",
          "newPassage": "BLake",
          "pid": "168",
          "selection": "1"
        },
        {
          "original": "[[East->Riverside Shore]]",
          "label": "East",
          "newPassage": "Riverside Shore",
          "pid": "22",
          "selection": "2"
        },
        {
          "original": "[[South->Forest Opening]]",
          "label": "South",
          "newPassage": "Forest Opening",
          "pid": "25",
          "selection": "3"
        },
        {
          "original": "[[West->BUnneeded]]",
          "label": "West",
          "newPassage": "BUnneeded",
          "pid": "178",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "You have passed through the flooded shore. The lake breaks into an accessible river to the east. The forest opens to the south."
    },
    {
      "name": "Forest Opening",
      "tags": "area",
      "pid": "25",
      "text": "An opening in the forest. A flat tree stump is located to the south. It seems possible to make something on it. The shore is accessible from the north.\n\n[[North->Flooded Shore]]\n[[East->BForest]] \n[[South->Raft Crafting I]]\n[[West->BHill]] \n[[Up->BAir]]\n[[Down->BFloor]]",
      "links": [
        {
          "original": "[[North->Flooded Shore]]",
          "label": "North",
          "newPassage": "Flooded Shore",
          "pid": "24",
          "selection": "1"
        },
        {
          "original": "[[East->BForest]]",
          "label": "East",
          "newPassage": "BForest",
          "pid": "164",
          "selection": "2"
        },
        {
          "original": "[[South->Raft Crafting I]]",
          "label": "South",
          "reqItem": "Greenheart Wood",
          "newPassage": "Raft Crafting I",
          "pid": "26",
          "selection": "3"
        },
        {
          "original": "[[West->BHill]]",
          "label": "West",
          "newPassage": "BHill",
          "pid": "167",
          "selection": "4"
        },
        {
          "original": "[[Up->BAir]]",
          "label": "Up",
          "newPassage": "BAir",
          "pid": "159",
          "selection": "5"
        },
        {
          "original": "[[Down->BFloor]]",
          "label": "Down",
          "newPassage": "BFloor",
          "pid": "158",
          "selection": "6"
        }
      ],
      "cleanText": "An opening in the forest. A flat tree stump is located to the south. It seems possible to make something on it. The shore is accessible from the north."
    },
    {
      "name": "Raft Crafting I",
      "speed":2,
      "tags": "automatic",
      "pid": "26",
      "text": "Mesompa: Hmm... Maybe... It might be possible to use what I have to get across the river...\n\n\n[[Auto->Raft Crafting II]]",
      "links": [
        {
          "original": "[[Auto->Raft Crafting II]]",
          "label": "Auto",
          "newPassage": "Raft Crafting II",
          "pid": "177",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: Hmm... Maybe... It might be possible to use what I have to get across the river..."
    },
    {
      "name": "River Start",
      "tags": "automatic",
      "speed":2,
      "pid": "27",
      "text": "You place the raft onto the river and hop on. It is time to head across!\n\n[[Auto->River I]]",
      "links": [
        {
          "original": "[[Auto->River I]]",
          "label": "Auto",
          "newPassage": "River I",
          "pid": "28",
          "selection": "1"
        }
      ],
      "cleanText": "You place the raft onto the river and hop on. It is time to head across!"
    },
    {
      "name": "River I",
      "tags": "automatic",
      "speed":2,
      "pid": "28",
      "text": "...The river keeps takes you east, away from the lake. \n\n[[Auto->River II]]",
      "links": [
        {
          "original": "[[Auto->River II]]",
          "label": "Auto",
          "newPassage": "River II",
          "pid": "29",
          "selection": "1"
        }
      ],
      "cleanText": "...The river keeps takes you east, away from the lake."
    },
    {
      "name": "River II",
      "tags": "automatic",
      "speed":2,
      "pid": "29",
      "text": "The river's tides are now dragging you further and further east, away from your goal.\n\n[[Auto->River III]]",
      "links": [
        {
          "original": "[[Auto->River III]]",
          "label": "Auto",
          "newPassage": "River III",
          "pid": "30",
          "selection": "1"
        }
      ],
      "cleanText": "The river's tides are now dragging you further and further east, away from your goal."
    },
    {
      "name": "River III",
      "tags": "automatic",
      "speed":3,
      "pid": "30",
      "text": "...This may have been a bad idea...\n\n[[Auto->River IV]]",
      "links": [
        {
          "original": "[[Auto->River IV]]",
          "label": "Auto",
          "newPassage": "River IV",
          "pid": "31",
          "selection": "1"
        }
      ],
      "cleanText": "...This may have been a bad idea..."
    },
    {
      "name": "River IV",
      "tags": "automatic",
      "speed":1,
      "pid": "31",
      "text": "...Uh-oh...\n\n[[Auto->River V]]",
      "links": [
        {
          "original": "[[Auto->River V]]",
          "label": "Auto",
          "newPassage": "River V",
          "pid": "32",
          "selection": "1"
        }
      ],
      "cleanText": "...Uh-oh..."
    },
    {
      "name": "River V",
      "tags": "automatic",
      "speed":2,
      "pid": "32",
      "text": "You spot a waterfall... And you are heading straight towards it.\n\n[[Auto->Waterfall Edge]]",
      "links": [
        {
          "original": "[[Auto->Waterfall Edge]]",
          "label": "Auto",
          "newPassage": "Waterfall Edge",
          "pid": "33",
          "selection": "1"
        }
      ],
      "cleanText": "You spot a waterfall... And you are heading straight towards it."
    },
    {
      "name": "Waterfall Edge",
      "tags": "automatic",
      "speed":1,
      "pid": "33",
      "text": "You brace for the fall...\n\n[[Auto->Waterfall Bottom]]",
      "links": [
        {
          "original": "[[Auto->Waterfall Bottom]]",
          "label": "Auto",
          "newPassage": "Waterfall Bottom",
          "pid": "35",
          "selection": "1"
        }
      ],
      "cleanText": "You brace for the fall..."
    },
    {
      "name": "Wreckage Beach",
	  "respawn": "1",
      "tags": "area",
      "pid": "34",
      "text": "You awaken here after falling from the waterfall and drifting across the sea onto a peninsula. There are pieces of your raft scattered around. They will be of no use. The beach continues east and south.\n\n[[East->Crystalline Beach]]\n[[South->White Sand Beach]]",
      "links": [
        {
          "original": "[[East->Crystalline Beach]]",
          "label": "East",
          "newPassage": "Crystalline Beach",
          "pid": "36",
          "selection": "1"
        },
        {
          "original": "[[South->White Sand Beach]]",
          "label": "South",
          "newPassage": "White Sand Beach",
          "pid": "38",
          "selection": "2"
        }
      ],
      "cleanText": "You awaken here after falling from the waterfall and drifting across the sea onto a peninsula. There are pieces of your raft scattered around. They will be of no use. The beach continues east and south."
    },
    {
      "name": "Waterfall Bottom",
	  "clearInv": "1",
      "tags": "automatic",
      "speed":3,
      "pid": "35",
      "text": "...And it doesn't matter, because it's a waterfall. You fall, and fall, and fall, until eventually you black out.\n[[Auto->Awaken I]]",
      "links": [
        {
          "original": "[[Auto->Awaken I]]",
          "label": "Auto",
          "newPassage": "Awaken I",
          "pid": "180",
          "selection": "1"
        }
      ],
      "cleanText": "...And it doesn't matter, because it's a waterfall. You fall, and fall, and fall, until eventually you black out."
    },
    {
      "name": "Crystalline Beach",
      "tags": "area",
      "pid": "36",
      "text": "A beach with large crystals of many colors jutting out of it. The beach continues west. To the north is a rocky coast. The beach transforms into a valley to the east.\n\n[[North->Rocky Coast]]\n[[East->Star Studded Valley]]\n[[South->Twisting Sand Dunes]] \n[[West->Wreckage Beach]]",
      "links": [
        {
          "original": "[[North->Rocky Coast]]",
          "label": "North",
          "newPassage": "Rocky Coast",
          "pid": "37",
          "selection": "1"
        },
        {
          "original": "[[East->Star Studded Valley]]",
          "label": "East",
          "newPassage": "Star Studded Valley",
          "pid": "40",
          "selection": "2"
        },
        {
          "original": "[[South->Twisting Sand Dunes]]",
          "label": "South",
          "newPassage": "Twisting Sand Dunes",
          "pid": "39",
          "selection": "3"
        },
        {
          "original": "[[West->Wreckage Beach]]",
          "label": "West",
          "newPassage": "Wreckage Beach",
          "pid": "34",
          "selection": "4"
        }
      ],
      "cleanText": "A beach with large crystals of many colors jutting out of it. The beach continues west. To the north is a rocky coast. The beach transforms into a valley to the east."
    },
    {
      "name": "Rocky Coast",
      "combatEncounter": {
					"name":"Gemstone Crab",
					"hp": 6,
					"damage": 1,
					"attacks":["ChargeR","Block","Charge","Block"]},
      "tags": "area",
      "pid": "37",
      "text": "A coast of the lake covered by rocks studded in bright gemstones. The gemstone crabs hide from your presence. The beach is south.\n\n[[South->Crystalline Beach]]",
      "links": [
        {
          "original": "[[South->Crystalline Beach]]",
          "label": "South",
          "newPassage": "Crystalline Beach",
          "pid": "36",
          "selection": "1"
        }
      ],
      "cleanText": "A coast of the lake covered by rocks studded in bright gemstones. The gemstone crabs hide from your presence. The beach is south."
    },
    {
      "name": "White Sand Beach",
      "tags": "area",
      "pid": "38",
      "text": "This part of the beach contains beautiful white sand. The beach continues to the north and becomes hilly to the east.\n\n[[North->Wreckage Beach]] \n[[East->Twisting Sand Dunes]]",
      "links": [
        {
          "original": "[[North->Wreckage Beach]]",
          "label": "North",
          "newPassage": "Wreckage Beach",
          "pid": "34",
          "selection": "1"
        },
        {
          "original": "[[East->Twisting Sand Dunes]]",
          "label": "East",
          "newPassage": "Twisting Sand Dunes",
          "pid": "39",
          "selection": "2"
        }
      ],
      "cleanText": "This part of the beach contains beautiful white sand. The beach continues to the north and becomes hilly to the east."
    },
    {
      "name": "Twisting Sand Dunes",
      "tags": "area",
      "pid": "39",
      "text": "You arrive at some dunes of sand surrounded by beaches. The sand gets stuck under your toenail. To the east is a small mesa.\n\n[[North->Crystalline Beach]]\n[[East->Mesa Plateau]]\n[[West->White Sand Beach]]",
      "links": [
        {
          "original": "[[North->Crystalline Beach]]",
          "label": "North",
          "newPassage": "Crystalline Beach",
          "pid": "36",
          "selection": "1"
        },
        {
          "original": "[[East->Mesa Plateau]]",
          "label": "East",
          "newPassage": "Mesa Plateau",
          "pid": "41",
          "selection": "2"
        },
        {
          "original": "[[West->White Sand Beach]]",
          "label": "West",
          "newPassage": "White Sand Beach",
          "pid": "38",
          "selection": "3"
        }
      ],
      "cleanText": "You arrive at some dunes of sand surrounded by beaches. The sand gets stuck under your toenail. To the east is a small mesa."
    },
    {
      "name": "Star Studded Valley",
      "tags": "area",
      "pid": "40",
      "text": "Looking above reveals that you are in a valley that shines bright like the night sky due to the gems imbedded into the walls. The valley continues east towards a pond. A stone bridge above encloses the space.\n\n[[East->Freshwater Pond]]\n[[West->Crystalline Beach]]",
      "links": [
        {
          "original": "[[East->Freshwater Pond]]",
          "label": "East",
          "newPassage": "Freshwater Pond",
          "pid": "44",
          "selection": "1"
        },
        {
          "original": "[[West->Crystalline Beach]]",
          "label": "West",
          "newPassage": "Crystalline Beach",
          "pid": "36",
          "selection": "2"
        }
      ],
      "cleanText": "Looking above reveals that you are in a valley that shines bright like the night sky due to the gems imbedded into the walls. The valley continues east towards a pond. A stone bridge above encloses the space."
    },
    {
      "name": "Mesa Plateau",
      "tags": "area",
      "pid": "41",
      "text": "A plateau where the sandy dunes at the west turn into a bright and colorful mesa. A natural stone bridge crosses above the lower valley to the north.\n\n[[North->Natural Bridge]]\n[[West->Twisting Sand Dunes]]",
      "links": [
        {
          "original": "[[North->Natural Bridge]]",
          "label": "North",
          "newPassage": "Natural Bridge",
          "pid": "42",
          "selection": "1"
        },
        {
          "original": "[[West->Twisting Sand Dunes]]",
          "label": "West",
          "newPassage": "Twisting Sand Dunes",
          "pid": "39",
          "selection": "2"
        }
      ],
      "cleanText": "A plateau where the sandy dunes at the west turn into a bright and colorful mesa. A natural stone bridge crosses above the lower valley to the north."
    },
    {
      "name": "Natural Bridge",
      "tags": "area",
      "pid": "42",
      "text": "A natural bridge formed between the mesa to the south and the ridge to the north.\n\n[[North->Rocky Ridge]]\n[[South->Mesa Plateau]] \n[[Down->Star Studded Valley]]",
      "links": [
        {
          "original": "[[North->Rocky Ridge]]",
          "label": "North",
          "newPassage": "Rocky Ridge",
          "pid": "43",
          "selection": "1"
        },
        {
          "original": "[[South->Mesa Plateau]]",
          "label": "South",
          "newPassage": "Mesa Plateau",
          "pid": "41",
          "selection": "2"
        },
        {
          "original": "[[Down->Star Studded Valley]]",
          "label": "Down",
          "newPassage": "Star Studded Valley",
          "pid": "40",
          "selection": "3"
        }
      ],
      "cleanText": "A natural bridge formed between the mesa to the south and the ridge to the north."
    },
    {
      "name": "Rocky Ridge",
	    "score": 10,
      "combatEncounter": {
					"name":"Angry Pelagornis",
					"hp": 5,
					"damage": 2,
					"attacks":["ChargeR","Charge","AttackR","Block"]},
      "tags": "area",
      "pid": "43",
      "text": "The ridge here is narrow and rocky. Angry baby birds chirp at you. To the south is the bridge you came from.\n\n[[South->Natural Bridge]]",
      "links": [
        {
          "original": "[[South->Natural Bridge]]",
          "label": "South",
          "newPassage": "Natural Bridge",
          "pid": "42",
          "selection": "1"
        }
      ],
      "cleanText": "The ridge here is narrow and rocky. Angry baby birds chirp at you. To the south is the bridge you came from."
    },
    {
      "name": "Freshwater Pond",
      "takeItem":"Fish",
      "tags": "area",
      "pid": "44",
      "text": "You arrive at a quaint pond with many fish in it. The valley to the west's light reflects upon the pond's surface. A beautiful green garden lies south. \n\n[[South->Shrub Garden]]\n[[West->Star Studded Valley]]",
      "links": [
        {
          "original": "[[South->Shrub Garden]]",
          "label": "South",
          "newPassage": "Shrub Garden",
          "pid": "45",
          "selection": "1"
        },
        {
          "original": "[[West->Star Studded Valley]]",
          "label": "West",
          "newPassage": "Star Studded Valley",
          "pid": "40",
          "selection": "2"
        }
      ],
      "cleanText": "You arrive at a quaint pond with many fish in it. The valley to the west's light reflects upon the pond's surface. A beautiful green garden lies south."
    },
    {
      "name": "Shrub Garden",
      "tags": "area",
      "pid": "45",
      "text": "You enter a garden filled with shrubs. The garden leads to a path south. Trees open up to reveal a jungle filled with sharp vines to the east. It seems difficult to cut through the vines and enter the jungle.\n\n[[North->Freshwater Pond]] \n[[East->Vine Jungle Entrance]]\n[[South->Stonestep Path]]",
      "links": [
        {
          "original": "[[North->Freshwater Pond]]",
          "label": "North",
          "newPassage": "Freshwater Pond",
          "pid": "44",
          "selection": "1"
        },
        {
          "original": "[[East->Vine Jungle Entrance]]",
          "reqItem": "Ilionite Shard",
          "label": "East",
          "newPassage": "Vine Jungle Entrance",
          "pid": "46",
          "selection": "2"
        },
        {
          "original": "[[South->Stonestep Path]]",
          "label": "South",
          "newPassage": "Stonestep Path",
          "pid": "47",
          "selection": "3"
        }
      ],
      "cleanText": "You enter a garden filled with shrubs. The garden leads to a path south. Trees open up to reveal a jungle filled with sharp vines to the east. It seems difficult to cut through the vines and enter the jungle."
    },
    {
      "name": "Vine Jungle Entrance",
      "tags": "area",
      "pid": "46",
      "text": "You find yourself at the entrance of the vine jungle.\n\n[[East->West Vine Jungle?]]\n[[West->Shrub Garden]]",
      "links": [
        {
          "original": "[[East->West Vine Jungle?]]",
          "label": "East",
          "newPassage": "West Vine Jungle?",
          "pid": "76",
          "selection": "1"
        },
        {
          "original": "[[West->Shrub Garden]]",
          "label": "West",
          "newPassage": "Shrub Garden",
          "pid": "45",
          "selection": "2"
        }
      ],
      "cleanText": "You find yourself at the entrance of the vine jungle."
    },
    {
      "name": "Stonestep Path",
      "tags": "area",
      "pid": "47",
      "text": "You are crossing a grassy path aligned with flat stones. South is a river, crossable by jumping across the stones. North leads to the green shrub garden.\n\n[[North->Shrub Garden]]\n[[South->River Crossing]]",
      "links": [
        {
          "original": "[[North->Shrub Garden]]",
          "label": "North",
          "newPassage": "Shrub Garden",
          "pid": "45",
          "selection": "1"
        },
        {
          "original": "[[South->River Crossing]]",
          "label": "South",
          "newPassage": "River Crossing",
          "pid": "48",
          "selection": "2"
        }
      ],
      "cleanText": "You are crossing a grassy path aligned with flat stones. South is a river, crossable by jumping across the stones. North leads to the green shrub garden."
    },
    {
      "name": "River Crossing",
      "tags": "area",
      "pid": "48",
      "text": "This river is crossable by hopping across the stones aligned in it. North takes you back towards the garden. South leads to flat land.\n\n[[North->Stonestep Path]] \n[[South->Geble Junction]]",
      "links": [
        {
          "original": "[[North->Stonestep Path]]",
          "label": "North",
          "newPassage": "Stonestep Path",
          "pid": "47",
          "selection": "1"
        },
        {
          "original": "[[South->Geble Junction]]",
          "label": "South",
          "newPassage": "Geble Junction",
          "pid": "49",
          "selection": "2"
        }
      ],
      "cleanText": "This river is crossable by hopping across the stones aligned in it. North takes you back towards the garden. South leads to flat land."
    },
    {
      "name": "Geble Junction",
      "tags": "area",
      "pid": "49",
      "text": "Standing in the center of your path is a wooden post in the ground. To the west you see a hunter camp. \n\n[[North->River Crossing]]\n[[South->Bush Marsh]]\n[[West->Geble Stow Dialogue I]]",
      "links": [
        {
          "original": "[[North->River Crossing]]",
          "label": "North",
          "newPassage": "River Crossing",
          "pid": "48",
          "selection": "1"
        },
        {
          "original": "[[South->Bush Marsh]]",
          "label": "South",
          "newPassage": "Bush Marsh",
          "pid": "63",
          "selection": "2"
        },
        {
          "original": "[[West->Geble Stow Dialogue I]]",
          "label": "West",
          "newPassage": "Geble Stow Dialogue I",
          "pid": "182",
          "selection": "3"
        }
      ],
      "cleanText": "Standing in the center of your path is a wooden post in the ground. To the west you see a hunter camp."
    },
    {
      "name": "Geble Stow East",
	  "respawn": "1",
      "tags": "area",
      "pid": "50",
      "text": "You are in Geble Stow, a large hunter camp established inside a valley next to the river. The camp extends south and west. The exit is to the east.\n\n[[East->Geble Junction]] \n[[South->Geble Stow South]]\n[[West->Geble Stow West]]",
      "links": [
        {
          "original": "[[East->Geble Junction]]",
          "label": "East",
          "newPassage": "Geble Junction",
          "pid": "49",
          "selection": "1"
        },
        {
          "original": "[[South->Geble Stow South]]",
          "label": "South",
          "newPassage": "Geble Stow South",
          "pid": "51",
          "selection": "2"
        },
        {
          "original": "[[West->Geble Stow West]]",
          "label": "West",
          "newPassage": "Geble Stow West",
          "pid": "52",
          "selection": "3"
        }
      ],
      "cleanText": "You are in Geble Stow, a large hunter camp established inside a valley next to the river. The camp extends south and west. The exit is to the east."
    },
    {
      "name": "Geble Stow South",
      "tags": "area",
      "pid": "51",
      "text": "The southern part of Geble Stow. The hunters here look particularly strong. The camp extends north.\n[[North->Geble Stow East]]",
      "links": [
        {
          "original": "[[North->Geble Stow East]]",
          "label": "North",
          "newPassage": "Geble Stow East",
          "pid": "50",
          "selection": "1"
        }
      ],
      "cleanText": "The southern part of Geble Stow. The hunters here look particularly strong. The camp extends north."
    },
    {
      "name": "Geble Stow West",
      "tags": "area",
      "pid": "52",
      "text": "The western side of Geble Stow. This camp is the biggest you've seen. The Geble Cave entrance is to the west. The camp extends to the east.\n\n[[East->Geble Stow East]]\n[[West->Geble Cave Entrance]]",
      "links": [
        {
          "original": "[[East->Geble Stow East]]",
          "label": "East",
          "newPassage": "Geble Stow East",
          "pid": "50",
          "selection": "1"
        },
        {
          "original": "[[West->Geble Cave Entrance]]",
          "label": "West",
          "newPassage": "Geble Cave Entrance",
          "pid": "53",
          "selection": "2"
        }
      ],
      "cleanText": "The western side of Geble Stow. This camp is the biggest you've seen. The Geble Cave entrance is to the west. The camp extends to the east."
    },
    {
      "name": "Geble Cave Entrance",
      "tags": "area",
      "pid": "53",
      "text": "You are at the entrance of Geble Cave. The path splits in all four directions, with the east path being the exit to Geble Stow.\n\n[[North->Geble Cave Slope]]\n[[East->Geble Stow West]]\n[[South->Geble Cave South]]\n[[West->Geble Cave West]]",
      "links": [
        {
          "original": "[[North->Geble Cave Slope]]",
          "label": "North",
          "newPassage": "Geble Cave Slope",
          "pid": "57",
          "selection": "1"
        },
        {
          "original": "[[East->Geble Stow West]]",
          "label": "East",
          "newPassage": "Geble Stow West",
          "pid": "52",
          "selection": "2"
        },
        {
          "original": "[[South->Geble Cave South]]",
          "label": "South",
          "newPassage": "Geble Cave South",
          "pid": "54",
          "selection": "3"
        },
        {
          "original": "[[West->Geble Cave West]]",
          "label": "West",
          "newPassage": "Geble Cave West",
          "pid": "58",
          "selection": "4"
        }
      ],
      "cleanText": "You are at the entrance of Geble Cave. The path splits in all four directions, with the east path being the exit to Geble Stow."
    },
    {
      "name": "Geble Cave South",
      "tags": "area",
      "pid": "54",
      "text": "The southernmost part of the cave. It bends to the east.\n\n[[North->Geble Cave Entrance]]\n[[East->Geble Cave Exit]]",
      "links": [
        {
          "original": "[[North->Geble Cave Entrance]]",
          "label": "North",
          "newPassage": "Geble Cave Entrance",
          "pid": "53",
          "selection": "1"
        },
        {
          "original": "[[East->Geble Cave Exit]]",
          "label": "East",
          "newPassage": "Geble Cave Exit",
          "pid": "55",
          "selection": "2"
        }
      ],
      "cleanText": "The southernmost part of the cave. It bends to the east."
    },
    {
      "name": "Geble Cave Exit",
      "tags": "area",
      "pid": "55",
      "text": "Light shines through from a southern exit to the cave. West, the cave bends back around.\n\n[[South->Rocky Pier]]",
      "links": [
        {
          "original": "[[South->Rocky Pier]]",
          "label": "South",
          "newPassage": "Rocky Pier",
          "pid": "56",
          "selection": "1"
        },
        {
          "original": "[[South->Geble Cave South]]",
          "label": "West",
          "newPassage": "Geble Cave South",
          "pid": "54",
          "selection": "2"
        }
      ],
      "cleanText": "Light shines through from a southern exit to the cave. West, the cave bends back around."
    },
    {
      "name": "Rocky Pier",
	    "score": 10,
      "combatEncounter": {
					"name":"Wrathful Plesio",
					"hp": 6,
					"damage": 2,
					"attacks":["ChargeR","ChargeL","Pierce"]},
      "tags": "area",
      "pid": "56",
      "text": "You find yourself at a rocky pier nested above the ocean. The view is quite nice. The plesio is defeated. North leads back into the Geble Cave.\n\n[[North->Geble Cave Exit]]",
      "links": [
        {
          "original": "[[North->Geble Cave Exit]]",
          "label": "North",
          "newPassage": "Geble Cave Exit",
          "pid": "55",
          "selection": "1"
        }
      ],
      "cleanText": "You find yourself at a rocky pier nested above the ocean. The view is quite nice. The plesio is defeated. North leads back into the Geble Cave."
    },
    {
      "name": "Geble Cave Slope",
      "tags": "area",
      "pid": "57",
      "text": "You find a rough slope that leads far down towards the east. The entrance is south heading up.\n\n[[East->Geble Cave Pond]]\n[[South->Geble Cave Entrance]]",
      "links": [
        {
          "original": "[[East->Geble Cave Pond]]",
          "label": "East",
          "newPassage": "Geble Cave Pond",
          "pid": "59",
          "selection": "1"
        },
        {
          "original": "[[South->Geble Cave Entrance]]",
          "label": "South",
          "newPassage": "Geble Cave Entrance",
          "pid": "53",
          "selection": "2"
        }
      ],
      "cleanText": "You find a rough slope that leads far down towards the east. The entrance is south heading up."
    },
    {
      "name": "Geble Cave West",
      "tags": "area",
      "pid": "58",
      "text": "The westernmost part of the cave. The cave bends north from here. The entrance is to the east.\n\n[[North->Geble Windowed Cave]]\n[[East->Geble Cave Entrance]]",
      "links": [
        {
          "original": "[[North->Geble Windowed Cave]]",
          "label": "North",
          "newPassage": "Geble Windowed Cave",
          "pid": "60",
          "selection": "1"
        },
        {
          "original": "[[East->Geble Cave Entrance]]",
          "label": "East",
          "newPassage": "Geble Cave Entrance",
          "pid": "53",
          "selection": "2"
        }
      ],
      "cleanText": "The westernmost part of the cave. The cave bends north from here. The entrance is to the east."
    },
    {
      "name": "Geble Cave Pond",
      "takeItem":"Fish",
      "tags": "area",
      "pid": "59",
      "text": "There is a small pond in this cave and an opening that leads out into the river. Fish can be seen swimming around in the pond. The cave slopes up to the west.\n\n[[West->Geble Cave Slope]]",
      "links": [
        {
          "original": "[[West->Geble Cave Slope]]",
          "label": "West",
          "newPassage": "Geble Cave Slope",
          "pid": "57",
          "selection": "1"
        }
      ],
      "cleanText": "There is a small pond in this cave and an opening that leads out into the river. Fish can be seen swimming around in the pond. The cave slopes up to the west."
    },
    {
      "name": "Geble Windowed Cave",
      "tags": "area",
      "pid": "60",
      "text": "Rays of light pour into the cave from holes poked into the outer cave wall. The smell of the ocean is quite plentiful here. South takes you to the exit, while east takes you deeper into the cave.\n\n[[East->Geble Cave Hallway]]\n[[South->Geble Cave West]]",
      "links": [
        {
          "original": "[[East->Geble Cave Hallway]]",
          "label": "East",
          "newPassage": "Geble Cave Hallway",
          "pid": "61",
          "selection": "1"
        },
        {
          "original": "[[South->Geble Cave West]]",
          "label": "South",
          "newPassage": "Geble Cave West",
          "pid": "58",
          "selection": "2"
        }
      ],
      "cleanText": "Rays of light pour into the cave from holes poked into the outer cave wall. The smell of the ocean is quite plentiful here. South takes you to the exit, while east takes you deeper into the cave."
    },
    {
      "name": "Geble Cave Hallway",
      "combatEncounter": {
					"name":"Biggest Bat",
					"hp": 2,
					"damage": 2,
					"attacks":["Attack","ChargeL","Pierce","Block"]},
      "tags": "area",
      "pid": "61",
      "text": "The cave here goes straight from east to west. The bats seemed to have disappeared.\n\n[[East->Geble Crystal Cavern]]\n[[West->Geble Windowed Cave]]",
      "links": [
        {
          "original": "[[East->Geble Crystal Cavern]]",
          "label": "East",
          "newPassage": "Geble Crystal Cavern",
          "pid": "62",
          "selection": "1"
        },
        {
          "original": "[[West->Geble Windowed Cave]]",
          "label": "West",
          "newPassage": "Geble Windowed Cave",
          "pid": "60",
          "selection": "2"
        }
      ],
      "cleanText": "The cave here goes straight from east to west. The bats seemed to have disappeared."
    },
    {
      "name": "Geble Crystal Cavern",
      "takeItem":"Ilionite Shard",
      "tags": "area",
      "pid": "62",
      "text": "You find a room with large shards of a gem piercing the ground. There are small shards scattered on the ground. This must be the Ilionite that Gronku told you about.\n\n[[West->Geble Cave Hallway]]",
      "links": [
        {
          "original": "[[West->Geble Cave Hallway]]",
          "label": "West",
          "newPassage": "Geble Cave Hallway",
          "pid": "61",
          "selection": "1"
        }
      ],
      "cleanText": "You find a room with large shards of a gem piercing the ground. There are small shards scattered on the ground. This must be the Ilionite that Gronku told you about."
    },
    {
      "name": "Bush Marsh",
      "takeItem":"Berries",
      "tags": "area",
      "pid": "63",
      "text": "A wet marsh with lots of bushes. To the north is the junction.\n\n[[North->Geble Junction]]\n[[East->Secret Cave]]",
      "links": [
        {
          "original": "[[North->Geble Junction]]",
          "label": "North",
          "newPassage": "Geble Junction",
          "pid": "49",
          "selection": "1"
        },
        {
          "original": "[[East->Secret Cave]]",
          "label": "East",
          "newPassage": "Secret Cave",
          "pid": "64",
          "selection": "2"
        }
      ],
      "cleanText": "A wet marsh with lots of bushes. To the north is the junction."
    },
    {
      "name": "Secret Cave",
      "combatEncounter": {
					"name":"Great Spider",
					"hp": 3,
					"damage": 4,
					"attacks":["ChargeR","Charge","AttackR"]},
	    "score": 20,
      "tags": "area",
      "pid": "64",
      "text": "A secret cave hidden behind the marsh. The remains of the great spider lie here.\n\n[[West->Bush Marsh]]",
      "links": [
        {
          "original": "[[West->Bush Marsh]]",
          "label": "West",
          "newPassage": "Bush Marsh",
          "pid": "63",
          "selection": "1"
        }
      ],
      "cleanText": "A secret cave hidden behind the marsh. The remains of the great spider lie here."
    },
    {
      "name": "Fruma Stede Dialogue I",
      "tags": "automatic",
      "speed":3,
      "pid": "65",
      "text": "Garuna, the Hunter: Hey, Mesompa. Now what're you looking at?\n\n[[Auto->Fruma Stede Dialogue II]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue II]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue II",
          "pid": "169",
          "selection": "1"
        }
      ],
      "cleanText": "Garuna, the Hunter: Hey, Mesompa. Now what're you looking at?"
    },
    {
      "name": "Center Vine Jungle?",
      "tags": "area",
      "pid": "66",
      "text": "You think you are in the center of the Vine Jungle, but the jungle's density makes it impossible to tell. There lays a large rock inside of a small clearing here.\n\n[[North->West Vine Jungle?]] \n[[East->Northeast Vine Jungle?]] \n[[South->South Vine Jungle?]] \n[[West->East Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->West Vine Jungle?]]",
          "label": "North",
          "newPassage": "West Vine Jungle?",
          "pid": "76",
          "selection": "1"
        },
        {
          "original": "[[East->Northeast Vine Jungle?]]",
          "label": "East",
          "newPassage": "Northeast Vine Jungle?",
          "pid": "69",
          "selection": "2"
        },
        {
          "original": "[[South->South Vine Jungle?]]",
          "label": "South",
          "newPassage": "South Vine Jungle?",
          "pid": "73",
          "selection": "3"
        },
        {
          "original": "[[West->East Vine Jungle?]]",
          "label": "West",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "4"
        }
      ],
      "cleanText": "You think you are in the center of the Vine Jungle, but the jungle's density makes it impossible to tell. There lays a large rock inside of a small clearing here."
    },
    {
      "name": "North Vine Jungle?",
      "tags": "area",
      "pid": "67",
      "text": "This looks like it could be the north part of the jungle. That is just a guess.\n\n[[North->West Vine Jungle?]] \n[[East->Center Vine Jungle?]] \n[[South->North Vine Jungle?]] \n[[West->South Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->West Vine Jungle?]]",
          "label": "North",
          "newPassage": "West Vine Jungle?",
          "pid": "76",
          "selection": "1"
        },
        {
          "original": "[[East->Center Vine Jungle?]]",
          "label": "East",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "2"
        },
        {
          "original": "[[South->North Vine Jungle?]]",
          "label": "South",
          "newPassage": "North Vine Jungle?",
          "pid": "67",
          "selection": "3"
        },
        {
          "original": "[[West->South Vine Jungle?]]",
          "label": "West",
          "newPassage": "South Vine Jungle?",
          "pid": "73",
          "selection": "4"
        }
      ],
      "cleanText": "This looks like it could be the north part of the jungle. That is just a guess."
    },
    {
      "name": "Northwest Vine Jungle?",
      "tags": "area",
      "pid": "68",
      "text": "You can smell an exit. No, wait, that's just a vine.\n\n[[North->Secret Ridge]]\n[[East->Center Vine Jungle?]] \n[[South->Southwest Vine Jungle?]]\n[[West->Northeast Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->Secret Ridge]]",
          "label": "North",
          "newPassage": "Secret Ridge",
          "pid": "75",
          "selection": "1"
        },
        {
          "original": "[[East->Center Vine Jungle?]]",
          "label": "East",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "2"
        },
        {
          "original": "[[South->Southwest Vine Jungle?]]",
          "label": "South",
          "newPassage": "Southwest Vine Jungle?",
          "pid": "72",
          "selection": "3"
        },
        {
          "original": "[[West->Northeast Vine Jungle?]]",
          "label": "West",
          "newPassage": "Northeast Vine Jungle?",
          "pid": "69",
          "selection": "4"
        }
      ],
      "cleanText": "You can smell an exit. No, wait, that's just a vine."
    },
    {
      "name": "Northeast Vine Jungle?",
      "tags": "area",
      "pid": "69",
      "text": "You begin to wonder if you'll ever make it out of the jungle. \n\n[[North->East Vine Jungle?]] \n[[East->West Vine Jungle?]] \n[[South->Southeast Vine Jungle?]] \n[[West->Vine Jungle Entrance]]",
      "links": [
        {
          "original": "[[North->East Vine Jungle?]]",
          "label": "North",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "1"
        },
        {
          "original": "[[East->West Vine Jungle?]]",
          "label": "East",
          "newPassage": "West Vine Jungle?",
          "pid": "76",
          "selection": "2"
        },
        {
          "original": "[[South->Southeast Vine Jungle?]]",
          "label": "South",
          "newPassage": "Southeast Vine Jungle?",
          "pid": "71",
          "selection": "3"
        },
        {
          "original": "[[West->Vine Jungle Entrance]]",
          "label": "West",
          "newPassage": "Vine Jungle Entrance",
          "pid": "46",
          "selection": "4"
        }
      ],
      "cleanText": "You begin to wonder if you'll ever make it out of the jungle."
    },
    {
      "name": "East Vine Jungle?",
      "tags": "area",
      "pid": "70",
      "text": "You are now very lost. You just need to keep looking.\n\n[[North->South Vine Jungle?]] \n[[East->Southeast Vine Jungle?]] \n[[South->Center Vine Jungle?]] \n[[West->East Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->South Vine Jungle?]]",
          "label": "North",
          "newPassage": "South Vine Jungle?",
          "pid": "73",
          "selection": "1"
        },
        {
          "original": "[[East->Southeast Vine Jungle?]]",
          "label": "East",
          "newPassage": "Southeast Vine Jungle?",
          "pid": "71",
          "selection": "2"
        },
        {
          "original": "[[South->Center Vine Jungle?]]",
          "label": "South",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "3"
        },
        {
          "original": "[[West->East Vine Jungle?]]",
          "label": "West",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "4"
        }
      ],
      "cleanText": "You are now very lost. You just need to keep looking."
    },
    {
      "name": "Southeast Vine Jungle?",
      "tags": "area",
      "pid": "71",
      "text": "This seems like it might be the southeast part of the vine jungle.\n\n[[North->Northwest Vine Jungle?]] \n[[East->Southwest Vine Jungle?]] \n[[South->North Vine Jungle?]] \n[[West->East Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->Northwest Vine Jungle?]]",
          "label": "North",
          "newPassage": "Northwest Vine Jungle?",
          "pid": "68",
          "selection": "1"
        },
        {
          "original": "[[East->Southwest Vine Jungle?]]",
          "label": "East",
          "newPassage": "Southwest Vine Jungle?",
          "pid": "72",
          "selection": "2"
        },
        {
          "original": "[[South->North Vine Jungle?]]",
          "label": "South",
          "newPassage": "North Vine Jungle?",
          "pid": "67",
          "selection": "3"
        },
        {
          "original": "[[West->East Vine Jungle?]]",
          "label": "West",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "4"
        }
      ],
      "cleanText": "This seems like it might be the southeast part of the vine jungle."
    },
    {
      "name": "Southwest Vine Jungle?",
      "tags": "area",
      "pid": "72",
      "text": "Keep on walking, you guess that this is the southwest part of the jungle.\n\n[[North->Southwest Vine Jungle?]] \n[[East->Center Vine Jungle?]] \n[[South->North Vine Jungle?]] \n[[West->Vine Jungle Exit]]",
      "links": [
        {
          "original": "[[North->Southwest Vine Jungle?]]",
          "label": "North",
          "newPassage": "Southwest Vine Jungle?",
          "pid": "72",
          "selection": "1"
        },
        {
          "original": "[[East->Center Vine Jungle?]]",
          "label": "East",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "2"
        },
        {
          "original": "[[South->North Vine Jungle?]]",
          "label": "South",
          "newPassage": "North Vine Jungle?",
          "pid": "67",
          "selection": "3"
        },
        {
          "original": "[[West->Vine Jungle Exit]]",
          "label": "West",
          "newPassage": "Vine Jungle Exit",
          "pid": "74",
          "selection": "4"
        }
      ],
      "cleanText": "Keep on walking, you guess that this is the southwest part of the jungle."
    },
    {
      "name": "South Vine Jungle?",
      "tags": "area",
      "pid": "73",
      "text": "The southernmost point in the jungle. Or is it?\n\n[[North->East Vine Jungle?]] \n[[East->Northeast Vine Jungle?]] \n[[South->Southeast Vine Jungle?]] \n[[West->South Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->East Vine Jungle?]]",
          "label": "North",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "1"
        },
        {
          "original": "[[East->Northeast Vine Jungle?]]",
          "label": "East",
          "newPassage": "Northeast Vine Jungle?",
          "pid": "69",
          "selection": "2"
        },
        {
          "original": "[[South->Southeast Vine Jungle?]]",
          "label": "South",
          "newPassage": "Southeast Vine Jungle?",
          "pid": "71",
          "selection": "3"
        },
        {
          "original": "[[West->South Vine Jungle?]]",
          "label": "West",
          "newPassage": "South Vine Jungle?",
          "pid": "73",
          "selection": "4"
        }
      ],
      "cleanText": "The southernmost point in the jungle. Or is it?"
    },
    {
      "name": "Vine Jungle Exit",
      "tags": "area",
      "pid": "74",
      "text": "!!! You find the exit to the very confusing vine jungle to your north!. A large vine extends south to the summit of the volcano.\n\n[[North->Vine Jungle Entrance]]\n[[South->Hanging Vine Bridge]]",
      "links": [
        {
          "original": "[[North->Vine Jungle Entrance]]",
          "label": "North",
          "newPassage": "Vine Jungle Entrance",
          "pid": "46",
          "selection": "1"
        },
        {
          "original": "[[South->Hanging Vine Bridge]]",
          "label": "South",
          "newPassage": "Hanging Vine Bridge",
          "pid": "77",
          "selection": "2"
        }
      ],
      "cleanText": "!!! You find the exit to the very confusing vine jungle to your north!. A large vine extends south to the summit of the volcano."
    },
    {
      "name": "Secret Ridge",
      "takeItem":"Berries",
	  "score": 20,
      "tags": "area",
      "pid": "75",
      "text": "You find an exit from the vine jungle. It is a dead-end. However, there is a row of ripe berry bushes. The entrance back into the jungle is south.\n\n[[South->Vine Jungle Entrance]]",
      "links": [
        {
          "original": "[[South->Vine Jungle Entrance]]",
          "label": "South",
          "newPassage": "Vine Jungle Entrance",
          "pid": "46",
          "selection": "1"
        }
      ],
      "cleanText": "You find an exit from the vine jungle. It is a dead-end. However, there is a row of ripe berry bushes. The entrance back into the jungle is south."
    },
    {
      "name": "West Vine Jungle?",
      "tags": "area",
      "pid": "76",
      "text": "After walking a distance, you think you are now in the western part of the jungle. However, the jungle's density makes it impossible to tell.\n\n[[North->East Vine Jungle?]] \n[[East->Center Vine Jungle?]]\n[[South->Northeast Vine Jungle?]] \n[[West->Center Vine Jungle?]]",
      "links": [
        {
          "original": "[[North->East Vine Jungle?]]",
          "label": "North",
          "newPassage": "East Vine Jungle?",
          "pid": "70",
          "selection": "1"
        },
        {
          "original": "[[East->Center Vine Jungle?]]",
          "label": "East",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "2"
        },
        {
          "original": "[[South->Northeast Vine Jungle?]]",
          "label": "South",
          "newPassage": "Northeast Vine Jungle?",
          "pid": "69",
          "selection": "3"
        },
        {
          "original": "[[West->Center Vine Jungle?]]",
          "label": "West",
          "newPassage": "Center Vine Jungle?",
          "pid": "66",
          "selection": "4"
        }
      ],
      "cleanText": "After walking a distance, you think you are now in the western part of the jungle. However, the jungle's density makes it impossible to tell."
    },
    {
      "name": "Hanging Vine Bridge",
      "tags": "area",
      "pid": "77",
      "text": "You are slowly going across the hanging vine bridge. North leads back into the vine jungle. South leads straight to the top of Scoria Summit.\n\n[[North->Vine Jungle Exit]]\n[[South->North Scoria Summit]]",
      "links": [
        {
          "original": "[[North->Vine Jungle Exit]]",
          "label": "North",
          "newPassage": "Vine Jungle Exit",
          "pid": "74",
          "selection": "1"
        },
        {
          "original": "[[South->North Scoria Summit]]",
          "label": "South",
          "newPassage": "North Scoria Summit",
          "pid": "78",
          "selection": "2"
        }
      ],
      "cleanText": "You are slowly going across the hanging vine bridge. North leads back into the vine jungle. South leads straight to the top of Scoria Summit."
    },
    {
      "name": "North Scoria Summit",
      "tags": "area",
      "pid": "78",
      "text": "As soon as you step foot onto the mountainside, the heat becomes known. The volcano's crater is directly south, so in order to cross you must go either east or west.\n\n[[North->Hanging Vine Bridge]]\n[[East->East Scoria Summit]]\n[[West->West Scoria Summit]]",
      "links": [
        {
          "original": "[[North->Hanging Vine Bridge]]",
          "label": "North",
          "newPassage": "Hanging Vine Bridge",
          "pid": "77",
          "selection": "1"
        },
        {
          "original": "[[East->East Scoria Summit]]",
          "label": "East",
          "newPassage": "East Scoria Summit",
          "pid": "79",
          "selection": "2"
        },
        {
          "original": "[[West->West Scoria Summit]]",
          "label": "West",
          "newPassage": "West Scoria Summit",
          "pid": "80",
          "selection": "3"
        }
      ],
      "cleanText": "As soon as you step foot onto the mountainside, the heat becomes known. The volcano's crater is directly south, so in order to cross you must go either east or west."
    },
    {
      "name": "East Scoria Summit",
      "tags": "area",
      "pid": "79",
      "text": "The eastern side of the summit. This is the hottest place you have ever been. South leads to the end of the mountain.\n\n[[North->North Scoria Summit]]\n[[South->South Scoria Summit]]",
      "links": [
        {
          "original": "[[North->North Scoria Summit]]",
          "label": "North",
          "newPassage": "North Scoria Summit",
          "pid": "78",
          "selection": "1"
        },
        {
          "original": "[[South->South Scoria Summit]]",
          "label": "South",
          "newPassage": "South Scoria Summit",
          "pid": "81",
          "selection": "2"
        }
      ],
      "cleanText": "The eastern side of the summit. This is the hottest place you have ever been. South leads to the end of the mountain."
    },
    {
      "name": "West Scoria Summit",
      "tags": "area",
      "pid": "80",
      "text": "The western side of the summit. The fires have even spread onto the ground. South leads to the end of the mountain.\n\n[[North->North Scoria Summit]]\n[[South->South Scoria Summit]]",
      "links": [
        {
          "original": "[[North->North Scoria Summit]]",
          "label": "North",
          "newPassage": "North Scoria Summit",
          "pid": "78",
          "selection": "1"
        },
        {
          "original": "[[South->South Scoria Summit]]",
          "label": "South",
          "newPassage": "South Scoria Summit",
          "pid": "81",
          "selection": "2"
        }
      ],
      "cleanText": "The western side of the summit. The fires have even spread onto the ground. South leads to the end of the mountain."
    },
    {
      "name": "South Scoria Summit",
	  "respawn": "1",
      "tags": "area",
      "pid": "81",
      "text": "The southern side of the summit. To the south lies a giant quetzal, blocking your path. It looks tough.\n\n[[East->East Scoria Summit]]\n[[South->Showdown Summit]]\n[[West->West Scoria Summit]]",
      "links": [
        {
          "original": "[[East->East Scoria Summit]]",
          "label": "East",
          "newPassage": "East Scoria Summit",
          "pid": "79",
          "selection": "1"
        },
        {
          "original": "[[South->Showdown Summit]]",
          "label": "South",
          "newPassage": "Showdown Summit",
          "pid": "82",
          "selection": "2"
        },
        {
          "original": "[[West->West Scoria Summit]]",
          "label": "West",
          "newPassage": "West Scoria Summit",
          "pid": "80",
          "selection": "3"
        }
      ],
      "cleanText": "The southern side of the summit. To the south lies a giant quetzal, blocking your path. It looks tough."
    },
    {
      "name": "Showdown Summit",
      "combatEncounter": {
					"name":"Reverent Quetzal",
					"hp": 7,
					"damage": 2,
					"attacks":["AttackL","ChargeL","Pierce","Block","Charge"]},
      "tags": "area",
      "pid": "82",
      "text": "The quetzal has been defeated. The summit's pier is directly south.\n\n[[South->Lookout Pier]]",
      "links": [
        {
          "original": "[[South->Lookout Pier]]",
          "label": "South",
          "newPassage": "Lookout Pier",
          "pid": "83",
          "selection": "1"
        }
      ],
      "cleanText": "The quetzal has been defeated. The summit's pier is directly south."
    },
    {
      "name": "Lookout Pier",
      "tags": "notext",
      "pid": "83",
      "text": "Finally, after a long journey, you reached the pier. This is the highest point Mesompa has ever been. \n\n[[Look Out->Part I Ending I]]",
      "links": [
        {
          "original": "[[Look Out->Part I Ending I]]",
          "label": "Look Out",
          "newPassage": "Part I Ending I",
          "pid": "189",
          "selection": "1"
        }
      ],
      "cleanText": "Finally, after a long journey, you reached the pier. This is the highest point Mesompa has ever been."
    },
    {
      "name": "Intermission",
      "tags": "notext",
      "pid": "84",
      "text": "____________________________________  __\n__  ____/__  __ \\__    |_  ___/__  / / /\n_  /    __  /_/ /_  /| |____ \\__  /_/ / \n/ /___  _  _, _/_  ___ |___/ /_  __  /  \n\\____/  /_/ |_| /_/  |_/____/ /_/ /_/   \n ________        __       __         \n|_   __  |      [  |     [  |        \n  | |_ \\_|,--.   | |.--.  | | .---.  \n  |  _|  `'_\\ :  | '/'`\\ \\| |/ /__\\\\ \n _| |_   // | |, |  \\__/ || || \\__., \n|_____|  \\'-;__/[__;.__.'[___]'.__.' \n                                     \n                                    \nPart II\n\n[[Continue->2nd Intro]]",
      "links": [
        {
          "original": "[[Continue->2nd Intro]]",
          "label": "Continue",
          "newPassage": "2nd Intro",
          "pid": "194",
          "selection": "1"
        }
      ],
      "cleanText": "____________________________________  __\n__  ____/__  __ \\__    |_  ___/__  / / /\n_  /    __  /_/ /_  /| |____ \\__  /_/ / \n/ /___  _  _, _/_  ___ |___/ /_  __  /  \n\\____/  /_/ |_| /_/  |_/____/ /_/ /_/   \n ________        __       __         \n|_   __  |      [  |     [  |        \n  | |_ \\_|,--.   | |.--.  | | .---.  \n  |  _|  `'_\\ :  | '/'`\\ \\| |/ /__\\\\ \n _| |_   // | |, |  \\__/ || || \\__., \n|_____|  \\'-;__/[__;.__.'[___]'.__.' \n                                     \n                                    \nPart II"
    },
    {
      "name": "Elohim Upper Bridge",
	  "respawn": "1",
      "tags": "area",
      "pid": "85",
      "text": "You are on the upper bridge of the Elohim. Captain Macrose waves at you. The bridge goes down to the west, and can be exited from the east.\n\n\n[[East->Hall I]]\n[[West->Elohim Lower Bridge]]\n[[Down->Elohim Lower Bridge]]",
      "links": [
        {
          "original": "[[East->Hall I]]",
          "label": "East",
          "newPassage": "Hall I",
          "pid": "87",
          "selection": "1"
        },
        {
          "original": "[[West->Elohim Lower Bridge]]",
          "label": "West",
          "newPassage": "Elohim Lower Bridge",
          "pid": "86",
          "selection": "2"
        },
        {
          "original": "[[Down->Elohim Lower Bridge]]",
          "label": "Down",
          "newPassage": "Elohim Lower Bridge",
          "pid": "86",
          "selection": "3"
        }
      ],
      "cleanText": "You are on the upper bridge of the Elohim. Captain Macrose waves at you. The bridge goes down to the west, and can be exited from the east."
    },
    {
      "name": "Elohim Lower Bridge",
      "tags": "area",
      "pid": "86",
      "text": "You are on the lower bridge of the Elohim. Here, many pilots and engineers are working their hardest to keep the Elohim and the meteor afloat each and every day.\n\n\n[[East->Elohim Upper Bridge]] \n[[Up->Elohim Upper Bridge]]",
      "links": [
        {
          "original": "[[East->Elohim Upper Bridge]]",
          "label": "East",
          "newPassage": "Elohim Upper Bridge",
          "pid": "85",
          "selection": "1"
        },
        {
          "original": "[[Up->Elohim Upper Bridge]]",
          "label": "Up",
          "newPassage": "Elohim Upper Bridge",
          "pid": "85",
          "selection": "2"
        }
      ],
      "cleanText": "You are on the lower bridge of the Elohim. Here, many pilots and engineers are working their hardest to keep the Elohim and the meteor afloat each and every day."
    },
    {
      "name": "Hall I",
      "tags": "area",
      "pid": "87",
      "text": "The main hallway in the Elohim going east to west. West leads directly into the bridge. To the north is a door into the male staff's barracks, whereas south leads to the female staff's barracks.\n\n[[North->Chief Barracks M]]\n[[East->Elohim Upper Bridge]]\n[[South->Chief Barracks F]]\n[[West->Hall II]]",
      "links": [
        {
          "original": "[[North->Chief Barracks M]]",
          "label": "North",
          "newPassage": "Chief Barracks M",
          "pid": "101",
          "selection": "1"
        },
        {
          "original": "[[East->Elohim Upper Bridge]]",
          "label": "West",
          "newPassage": "Elohim Upper Bridge",
          "pid": "85",
          "selection": "2"
        },
        {
          "original": "[[South->Chief Barracks F]]",
          "label": "South",
          "newPassage": "Chief Barracks F",
          "pid": "102",
          "selection": "3"
        },
        {
          "original": "[[West->Hall II]]",
          "label": "East",
          "newPassage": "Hall II",
          "pid": "88",
          "selection": "4"
        }
      ],
      "cleanText": "The main hallway in the Elohim going east to west. West leads directly into the bridge. To the north is a door into the male staff's barracks, whereas south leads to the female staff's barracks."
    },
    {
      "name": "Hall II",
      "tags": "area",
      "pid": "88",
      "text": "The main hallway in the Elohim going east to west.\n\n[[East->Hall I]]\n[[West->Hall III]]",
      "links": [
        {
          "original": "[[East->Hall I]]",
          "label": "West",
          "newPassage": "Hall I",
          "pid": "87",
          "selection": "1"
        },
        {
          "original": "[[West->Hall III]]",
          "label": "East",
          "newPassage": "Hall III",
          "pid": "89",
          "selection": "2"
        }
      ],
      "cleanText": "The main hallway in the Elohim going east to west."
    },
    {
      "name": "Hall III",
      "tags": "area",
      "pid": "89",
      "text": "An intersection between the east-west main hall and the north-south library hall.\n\n\n[[North->Library Hall III]]\n[[East->Hall II]]\n[[South->Library Hall II]]\n[[West->Hall IV]]",
      "links": [
        {
          "original": "[[North->Library Hall III]]",
          "label": "North",
          "newPassage": "Library Hall III",
          "pid": "95",
          "selection": "1"
        },
        {
          "original": "[[East->Hall II]]",
          "label": "West",
          "newPassage": "Hall II",
          "pid": "88",
          "selection": "2"
        },
        {
          "original": "[[South->Library Hall II]]",
          "label": "South",
          "newPassage": "Library Hall II",
          "pid": "94",
          "selection": "3"
        },
        {
          "original": "[[West->Hall IV]]",
          "label": "East",
          "newPassage": "Hall IV",
          "pid": "90",
          "selection": "4"
        }
      ],
      "cleanText": "An intersection between the east-west main hall and the north-south library hall."
    },
    {
      "name": "Hall IV",
      "tags": "area",
      "pid": "90",
      "text": "The main hallway in the Elohim going east to west.\n\n[[East->Hall III]]\n[[West->Hall V]]",
      "links": [
        {
          "original": "[[East->Hall III]]",
          "label": "West",
          "newPassage": "Hall III",
          "pid": "89",
          "selection": "1"
        },
        {
          "original": "[[West->Hall V]]",
          "label": "East",
          "newPassage": "Hall V",
          "pid": "91",
          "selection": "2"
        }
      ],
      "cleanText": "The main hallway in the Elohim going east to west."
    },
    {
      "name": "Hall V",
      "tags": "area",
      "pid": "91",
      "text": "An intersection between the east-west main hall and the north-south lifehold hall. The exit to the Elohim is located directly to your east, you will need your ID card in order to pass. \n\n[[North->Lifehold Hall IV]]\n[[East->Hall IV]]\n[[South->Lifehold Hall III]]\n[[West->Elohim Exit Door]]",
      "links": [
        {
          "original": "[[North->Lifehold Hall IV]]",
          "label": "North",
          "newPassage": "Lifehold Hall IV",
          "pid": "99",
          "selection": "1"
        },
        {
          "original": "[[East->Hall IV]]",
          "label": "West",
          "newPassage": "Hall IV",
          "pid": "90",
          "selection": "2"
        },
        {
          "original": "[[South->Lifehold Hall III]]",
          "label": "South",
          "newPassage": "Lifehold Hall III",
          "pid": "98",
          "selection": "3"
        },
        {
          "original": "[[West->Elohim Exit Door]]",
          "label": "East",
          "reqItem": "ID",
          "newPassage": "Elohim Exit Door",
          "pid": "92",
          "selection": "4"
        }
      ],
      "cleanText": "An intersection between the east-west main hall and the north-south lifehold hall. The exit to the Elohim is located directly to your east, you will need your ID card in order to pass."
    },
    {
      "name": "Elohim Exit Door",
      "tags": "notext",
      "pid": "92",
      "text": "You suit up to be able to survive without the Elohim's air supply and step outside onto the meteor. Your next goal is to unlock the gates and reach the emergency eject button. You step out onto the patio outside of the Elohim.\n\n[[Continue->Elohim Exterior Patio]]",
      "links": [
        {
          "original": "[[Continue->Elohim Exterior Patio]]",
          "label": "Continue",
          "newPassage": "Elohim Exterior Patio",
          "pid": "115",
          "selection": "1"
        }
      ],
      "cleanText": "You suit up to be able to survive without the Elohim's air supply and step outside onto the meteor. Your next goal is to unlock the gates and reach the emergency eject button. You step out onto the patio outside of the Elohim."
    },
    {
      "name": "Library Hall I",
      "tags": "area",
      "pid": "93",
      "text": "The library hallway in the Elohim going north to south.. The Elohim's main computer is located to the west and the Library of Knowledge is east.\n\n[[North->Library Hall II]]\n[[East->Library of Knowledge]]\n[[West->Super Computer]]",
      "links": [
        {
          "original": "[[North->Library Hall II]]",
          "label": "North",
          "newPassage": "Library Hall II",
          "pid": "94",
          "selection": "1"
        },
        {
          "original": "[[East->Library of Knowledge]]",
          "label": "East",
          "newPassage": "Library of Knowledge",
          "pid": "105",
          "selection": "2"
        },
        {
          "original": "[[West->Super Computer]]",
          "label": "West",
          "newPassage": "Super Computer",
          "pid": "106",
          "selection": "3"
        }
      ],
      "cleanText": "The library hallway in the Elohim going north to south.. The Elohim's main computer is located to the west and the Library of Knowledge is east."
    },
    {
      "name": "Library Hall II",
      "tags": "area",
      "pid": "94",
      "text": "The library hallway in the Elohim going north to south..\n\n[[North->Hall III]]\n[[South->Library Hall I]]",
      "links": [
        {
          "original": "[[North->Hall III]]",
          "label": "North",
          "newPassage": "Hall III",
          "pid": "89",
          "selection": "1"
        },
        {
          "original": "[[South->Library Hall I]]",
          "label": "South",
          "newPassage": "Library Hall I",
          "pid": "93",
          "selection": "2"
        }
      ],
      "cleanText": "The library hallway in the Elohim going north to south.."
    },
    {
      "name": "Library Hall III",
      "tags": "area",
      "pid": "95",
      "text": "The library hallway in the Elohim going north to south..\n\n\n[[North->Library Hall IV]]\n[[South->Hall III]]",
      "links": [
        {
          "original": "[[North->Library Hall IV]]",
          "label": "North",
          "newPassage": "Library Hall IV",
          "pid": "96",
          "selection": "1"
        },
        {
          "original": "[[South->Hall III]]",
          "label": "South",
          "newPassage": "Hall III",
          "pid": "89",
          "selection": "2"
        }
      ],
      "cleanText": "The library hallway in the Elohim going north to south.."
    },
    {
      "name": "Library Hall IV",
      "tags": "area",
      "pid": "96",
      "text": "The library hallway in the Elohim going north to south.. The DNA Core is located west, whereas the Library of Culture is located east.\n\n[[East->Library of Culture]]\n[[South->Library Hall III]]\n[[West->DNA Core]]",
      "links": [
        {
          "original": "[[East->Library of Culture]]",
          "label": "East",
          "newPassage": "Library of Culture",
          "pid": "104",
          "selection": "1"
        },
        {
          "original": "[[South->Library Hall III]]",
          "label": "South",
          "newPassage": "Library Hall III",
          "pid": "95",
          "selection": "2"
        },
        {
          "original": "[[West->DNA Core]]",
          "label": "West",
          "newPassage": "DNA Core",
          "pid": "103",
          "selection": "3"
        }
      ],
      "cleanText": "The library hallway in the Elohim going north to south.. The DNA Core is located west, whereas the Library of Culture is located east."
    },
    {
      "name": "Lifehold Hall II",
      "tags": "area",
      "pid": "97",
      "text": "The lifehold hallway in the Elohim going north to south. The maintenance staff's barracks are located to your east..\n\n[[North->Lifehold Hall III]]\n[[East->Maintenance Barracks]]\n[[South->Lifehold Hall I]]",
      "links": [
        {
          "original": "[[North->Lifehold Hall III]]",
          "label": "North",
          "newPassage": "Lifehold Hall III",
          "pid": "98",
          "selection": "1"
        },
        {
          "original": "[[East->Maintenance Barracks]]",
          "label": "East",
          "newPassage": "Maintenance Barracks",
          "pid": "114",
          "selection": "2"
        },
        {
          "original": "[[South->Lifehold Hall I]]",
          "label": "South",
          "newPassage": "Lifehold Hall I",
          "pid": "107",
          "selection": "3"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. The maintenance staff's barracks are located to your east.."
    },
    {
      "name": "Lifehold Hall III",
      "tags": "area",
      "pid": "98",
      "text": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west.\n\n[[North->Hall V]]\n[[South->Lifehold Hall II]]\n[[West->Lifehold II]]",
      "links": [
        {
          "original": "[[North->Hall V]]",
          "label": "North",
          "newPassage": "Hall V",
          "pid": "91",
          "selection": "1"
        },
        {
          "original": "[[South->Lifehold Hall II]]",
          "label": "South",
          "newPassage": "Lifehold Hall II",
          "pid": "97",
          "selection": "2"
        },
        {
          "original": "[[West->Lifehold II]]",
          "label": "West",
          "newPassage": "Lifehold II",
          "pid": "110",
          "selection": "3"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west."
    },
    {
      "name": "Lifehold Hall IV",
      "tags": "area",
      "pid": "99",
      "text": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west.\n\n[[North->Lifehold Hall V]]\n[[South->Hall V]]\n[[West->Lifehold III]]",
      "links": [
        {
          "original": "[[North->Lifehold Hall V]]",
          "label": "North",
          "newPassage": "Lifehold Hall V",
          "pid": "100",
          "selection": "1"
        },
        {
          "original": "[[South->Hall V]]",
          "label": "South",
          "newPassage": "Hall V",
          "pid": "91",
          "selection": "2"
        },
        {
          "original": "[[West->Lifehold III]]",
          "label": "West",
          "newPassage": "Lifehold III",
          "pid": "111",
          "selection": "3"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west."
    },
    {
      "name": "Lifehold Hall V",
      "tags": "area",
      "pid": "100",
      "text": "The lifehold hallway in the Elohim going north to south. The Infinity Generator is to your east.\n\n[[North->Lifehold Hall VI]]\n[[East->Infinity Generator]]\n[[South->Lifehold Hall IV]]",
      "links": [
        {
          "original": "[[North->Lifehold Hall VI]]",
          "label": "North",
          "newPassage": "Lifehold Hall VI",
          "pid": "108",
          "selection": "1"
        },
        {
          "original": "[[East->Infinity Generator]]",
          "label": "East",
          "newPassage": "Infinity Generator",
          "pid": "113",
          "selection": "2"
        },
        {
          "original": "[[South->Lifehold Hall IV]]",
          "label": "South",
          "newPassage": "Lifehold Hall IV",
          "pid": "99",
          "selection": "3"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. The Infinity Generator is to your east."
    },
    {
      "name": "Chief Barracks M",
      "takeItem":"Snack",
      "tags": "area",
      "pid": "101",
      "text": "This is the male staff's barracks. This is where the captain and many of the staff rest. 2nd shift is currently sleeping. There are snacks in here. You have no reason to be here.\n\n[[South->Hall I]]",
      "links": [
        {
          "original": "[[South->Hall I]]",
          "label": "South",
          "newPassage": "Hall I",
          "pid": "87",
          "selection": "1"
        }
      ],
      "cleanText": "This is the male staff's barracks. This is where the captain and many of the staff rest. 2nd shift is currently sleeping. There are snacks in here. You have no reason to be here."
    },
    {
      "name": "Chief Barracks F",
      "takeItem":"ID",
      "tags": "area",
      "pid": "102",
      "text": "This is the female staff's barracks. This is where you and your fellow staff rest. 2nd shift is currently sleeping. Your possessions are located here.\n\n[[North->Hall I]]",
      "links": [
        {
          "original": "[[North->Hall I]]",
          "label": "North",
          "newPassage": "Hall I",
          "pid": "87",
          "selection": "1"
        }
      ],
      "cleanText": "This is the female staff's barracks. This is where you and your fellow staff rest. 2nd shift is currently sleeping. Your possessions are located here."
    },
    {
      "name": "DNA Core",
	  "score": 10,
      "tags": "area",
      "pid": "103",
      "text": "You are at the DNA Core. DNA of every species from your home planet is stored here. DNA donated from famous and important people also is stored here. If destroyed, it would be a catastrophe.\n\n[[East->Library Hall IV]]",
      "links": [
        {
          "original": "[[East->Library Hall IV]]",
          "label": "East",
          "newPassage": "Library Hall IV",
          "pid": "96",
          "selection": "1"
        }
      ],
      "cleanText": "You are at the DNA Core. DNA of every species from your home planet is stored here. DNA donated from famous and important people also is stored here. If destroyed, it would be a catastrophe."
    },
    {
      "name": "Library of Culture",
      "tags": "area",
      "pid": "104",
      "text": "You step foot into the Library of Culture. The culture of your people is stored here. All art created by your race is here. The destruction of this place would essentially erase all knowledge of your people.\n\n[[West->Library Hall IV]]",
      "links": [
        {
          "original": "[[West->Library Hall IV]]",
          "label": "West",
          "newPassage": "Library Hall IV",
          "pid": "96",
          "selection": "1"
        }
      ],
      "cleanText": "You step foot into the Library of Culture. The culture of your people is stored here. All art created by your race is here. The destruction of this place would essentially erase all knowledge of your people."
    },
    {
      "name": "Library of Knowledge",
      "tags": "area",
      "pid": "105",
      "text": "You find yourself in the Library of Knowledge. The sum of all knowledge is stored digitally here. The destruction of this place would result in your people becoming nothing more than barbaric tribesmen.\n\n[[West->Library Hall I]]",
      "links": [
        {
          "original": "[[West->Library Hall I]]",
          "label": "West",
          "newPassage": "Library Hall I",
          "pid": "93",
          "selection": "1"
        }
      ],
      "cleanText": "You find yourself in the Library of Knowledge. The sum of all knowledge is stored digitally here. The destruction of this place would result in your people becoming nothing more than barbaric tribesmen."
    },
    {
      "name": "Super Computer",
      "tags": "area",
      "pid": "106",
      "text": "You walk into the Super Computer room. All calculations on the meteor and the Elohim are performed here. The very best maintenance staff are currently working their vey hardest. It is best not to touch anything.\n\n[[East->Library Hall I]]",
      "links": [
        {
          "original": "[[East->Library Hall I]]",
          "label": "East",
          "newPassage": "Library Hall I",
          "pid": "93",
          "selection": "1"
        }
      ],
      "cleanText": "You walk into the Super Computer room. All calculations on the meteor and the Elohim are performed here. The very best maintenance staff are currently working their vey hardest. It is best not to touch anything."
    },
    {
      "name": "Lifehold Hall I",
      "tags": "area",
      "pid": "107",
      "text": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west.\n\n[[North->Lifehold Hall II]]\n[[West->Lifehold I]]",
      "links": [
        {
          "original": "[[North->Lifehold Hall II]]",
          "label": "North",
          "newPassage": "Lifehold Hall II",
          "pid": "97",
          "selection": "1"
        },
        {
          "original": "[[West->Lifehold I]]",
          "label": "West",
          "newPassage": "Lifehold I",
          "pid": "109",
          "selection": "2"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west."
    },
    {
      "name": "Lifehold Hall VI",
      "tags": "area",
      "pid": "108",
      "text": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west.\n\n[[South->Lifehold Hall V]]\n[[West->Lifehold IV]]",
      "links": [
        {
          "original": "[[South->Lifehold Hall V]]",
          "label": "South",
          "newPassage": "Lifehold Hall V",
          "pid": "100",
          "selection": "1"
        },
        {
          "original": "[[West->Lifehold IV]]",
          "label": "West",
          "newPassage": "Lifehold IV",
          "pid": "112",
          "selection": "2"
        }
      ],
      "cleanText": "The lifehold hallway in the Elohim going north to south. A part of the Lifehold is located to your west."
    },
    {
      "name": "Lifehold I",
      "tags": "area",
      "pid": "109",
      "text": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains the upperclass: the rich, the famous, and the important.\n\n[[East->Lifehold Hall I]]",
      "links": [
        {
          "original": "[[East->Lifehold Hall I]]",
          "label": "East",
          "newPassage": "Lifehold Hall I",
          "pid": "107",
          "selection": "1"
        }
      ],
      "cleanText": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains the upperclass: the rich, the famous, and the important."
    },
    {
      "name": "Lifehold II",
      "tags": "area",
      "pid": "110",
      "text": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the men who were diligently working to protect their families before the Elohim departed.\n\n[[East->Lifehold Hall III]]",
      "links": [
        {
          "original": "[[East->Lifehold Hall III]]",
          "label": "East",
          "newPassage": "Lifehold Hall III",
          "pid": "98",
          "selection": "1"
        }
      ],
      "cleanText": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the men who were diligently working to protect their families before the Elohim departed."
    },
    {
      "name": "Lifehold III",
      "tags": "area",
      "pid": "111",
      "text": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the women who were taking care of their families day after day before the Elohim departed.\n\n[[East->Lifehold Hall IV]]",
      "links": [
        {
          "original": "[[East->Lifehold Hall IV]]",
          "label": "East",
          "newPassage": "Lifehold Hall IV",
          "pid": "99",
          "selection": "1"
        }
      ],
      "cleanText": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the women who were taking care of their families day after day before the Elohim departed."
    },
    {
      "name": "Lifehold IV",
      "tags": "area",
      "pid": "112",
      "text": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the children born before the Elohim departed. They are relying on you.\n\n[[East->Lifehold Hall VI]]",
      "links": [
        {
          "original": "[[East->Lifehold Hall VI]]",
          "label": "East",
          "newPassage": "Lifehold Hall VI",
          "pid": "108",
          "selection": "1"
        }
      ],
      "cleanText": "A part of the Lifehold. The Lifehold contains all people currently alive sleeping soundly in cryogenic sleep. They have been here for three generations, waiting for the day they can arrive at their new home. This part contains all the children born before the Elohim departed. They are relying on you."
    },
    {
      "name": "Infinity Generator",
      "tags": "area",
      "pid": "113",
      "text": "You look into the Infinity Generator room. This is a high-tech generator that is able to produce an infinite loop of energy. Maintenance staff are keeping it running.\n\n[[West->Lifehold Hall V]]",
      "links": [
        {
          "original": "[[West->Lifehold Hall V]]",
          "label": "West",
          "newPassage": "Lifehold Hall V",
          "pid": "100",
          "selection": "1"
        }
      ],
      "cleanText": "You look into the Infinity Generator room. This is a high-tech generator that is able to produce an infinite loop of energy. Maintenance staff are keeping it running."
    },
    {
      "name": "Maintenance Barracks",
      "combatEncounter": {
					"name":"Angry Staff",
					"hp": 4,
					"damage": 5,
					"attacks":["AttackR","ChargeR","Block"]},
      "tags": "area",
      "pid": "114",
      "text": "The maintenance barracks. The maintenance staff that you knocked out is calmly sleeping on the floor. You have no reason to be here.\n\n[[West->Lifehold Hall II]]",
      "links": [
        {
          "original": "[[West->Lifehold Hall II]]",
          "label": "West",
          "newPassage": "Lifehold Hall II",
          "pid": "97",
          "selection": "1"
        }
      ],
      "cleanText": "The maintenance barracks. The maintenance staff that you knocked out is calmly sleeping on the floor. You have no reason to be here."
    },
    {
      "name": "Elohim Exterior Patio",
	  "respawn":"1",
      "tags": "area",
      "pid": "115",
      "text": "A patio that ramps up and into the Elohim's exit. The Earth Gate looms in the south. The Great Pillar is to the east.\n\n[[North->Artificial Hill]]\n[[East->Western Great Pillar Gate]]\n[[South->Elohim Datacenter]]",
      "links": [
        {
          "original": "[[North->Artificial Hill]]",
          "label": "North",
          "newPassage": "Artificial Hill",
          "pid": "116",
          "selection": "1"
        },
        {
          "original": "[[East->Western Great Pillar Gate]]",
          "label": "East",
          "newPassage": "Western Great Pillar Gate",
          "pid": "117",
          "selection": "2"
        },
        {
          "original": "[[South->Elohim Datacenter]]",
          "label": "South",
          "newPassage": "Elohim Datacenter",
          "pid": "118",
          "selection": "3"
        }
      ],
      "cleanText": "A patio that ramps up and into the Elohim's exit. The Earth Gate looms in the south. The Great Pillar is to the east."
    },
    {
      "name": "Artificial Hill",
      "tags": "area",
      "pid": "116",
      "text": "An artificially made hill. At the top is a dusty offline lamp. The red park is east, the Elohim exit is south.\n\n[[East->Red Park]]\n[[South->Elohim Exterior Patio]]",
      "links": [
        {
          "original": "[[East->Red Park]]",
          "label": "East",
          "newPassage": "Red Park",
          "pid": "120",
          "selection": "1"
        },
        {
          "original": "[[South->Elohim Exterior Patio]]",
          "label": "South",
          "newPassage": "Elohim Exterior Patio",
          "pid": "115",
          "selection": "2"
        }
      ],
      "cleanText": "An artificially made hill. At the top is a dusty offline lamp. The red park is east, the Elohim exit is south."
    },
    {
      "name": "Western Great Pillar Gate",
      "tags": "area",
      "pid": "117",
      "text": "You arrive at the gate to the Great Pillar leading east. To the north is the red park. The Earth Gate is south.\n\n[[North->Red Park]]\n[[East->West Pillar Lore]]\n[[South->Earth Gate]]\n[[West->Elohim Exterior Patio]]",
      "links": [
        {
          "original": "[[North->Red Park]]",
          "label": "North",
          "newPassage": "Red Park",
          "pid": "120",
          "selection": "1"
        },
        {
          "original": "[[East->West Pillar Lore]]",
          "label": "East",
          "newPassage": "West Pillar Lore",
          "pid": "213",
          "selection": "2"
        },
        {
          "original": "[[South->Earth Gate]]",
          "label": "South",
          "newPassage": "Earth Gate",
          "pid": "119",
          "selection": "3"
        },
        {
          "original": "[[West->Elohim Exterior Patio]]",
          "label": "West",
          "newPassage": "Elohim Exterior Patio",
          "pid": "115",
          "selection": "4"
        }
      ],
      "cleanText": "You arrive at the gate to the Great Pillar leading east. To the north is the red park. The Earth Gate is south."
    },
    {
      "name": "Elohim Datacenter",
      "tags": "area",
      "pid": "118",
      "text": "Next to the wall of the Elohim is a large screen. This used to be the Elohim Datacenter but has been disabled for generations. The entrance to the Elohim is to the north. The Earth Gate is east.\n\n[[North->Elohim Exterior Patio]]\n[[East->Earth Gate]]",
      "links": [
        {
          "original": "[[North->Elohim Exterior Patio]]",
          "label": "North",
          "newPassage": "Elohim Exterior Patio",
          "pid": "115",
          "selection": "1"
        },
        {
          "original": "[[East->Earth Gate]]",
          "label": "East",
          "newPassage": "Earth Gate",
          "pid": "119",
          "selection": "2"
        }
      ],
      "cleanText": "Next to the wall of the Elohim is a large screen. This used to be the Elohim Datacenter but has been disabled for generations. The entrance to the Elohim is to the north. The Earth Gate is east."
    },
    {
      "name": "Earth Gate",
      "tags": "area",
      "pid": "119",
      "text": "You arrive at the entrance to the Earth Gate. To pass south, you will need the Earth Ticket.\n\n\n[[North->Western Great Pillar Gate]]\n[[West->Elohim Datacenter]]\n[[South->Desert Sands]]",
      "links": [
        {
          "original": "[[North->Western Great Pillar Gate]]",
          "label": "North",
          "newPassage": "Western Great Pillar Gate",
          "pid": "117",
          "selection": "1"
        },
        {
          "original": "[[West->Elohim Datacenter]]",
          "label": "West",
          "newPassage": "Elohim Datacenter",
          "pid": "118",
          "selection": "2"
        },
        {
          "original": "[[South->Desert Sands]]",
          "label": "South",
          "reqItem": "E Ticket",
          "newPassage": "Desert Sands",
          "pid": "139",
          "selection": "3"
        }
      ],
      "cleanText": "You arrive at the entrance to the Earth Gate. To pass south, you will need the Earth Ticket."
    },
    {
      "name": "Red Park",
      "tags": "area",
      "pid": "120",
      "text": "An old red park that hasn't been in use for years. There is still a fake fire burning in the center. An abandoned city can be seen to the north. The Earth Gate is south.\n\n[[North->Unterraformed Meteor]]\n[[East->Artificial Flatlands]]\n[[South->Western Great Pillar Gate]]\n[[West->Artificial Hill]]",
      "links": [
        {
          "original": "[[North->Unterraformed Meteor]]",
          "label": "North",
          "newPassage": "Unterraformed Meteor",
          "pid": "121",
          "selection": "1"
        },
        {
          "original": "[[East->Artificial Flatlands]]",
          "label": "East",
          "newPassage": "Artificial Flatlands",
          "pid": "122",
          "selection": "2"
        },
        {
          "original": "[[South->Western Great Pillar Gate]]",
          "label": "South",
          "newPassage": "Western Great Pillar Gate",
          "pid": "117",
          "selection": "3"
        },
        {
          "original": "[[West->Artificial Hill]]",
          "label": "West",
          "newPassage": "Artificial Hill",
          "pid": "116",
          "selection": "4"
        }
      ],
      "cleanText": "An old red park that hasn't been in use for years. There is still a fake fire burning in the center. An abandoned city can be seen to the north. The Earth Gate is south."
    },
    {
      "name": "Unterraformed Meteor",
      "tags": "area",
      "pid": "121",
      "text": "The ground that you are standing on can be easily noticed as unterraformed. The artificial grass has been torn and is no longer in this place. The unterraformed desert continues north. The red park is directly south of here.\n\n[[North->Meteoric Desert]]\n[[East->Meteor Crater]]\n[[South->Red Park]]",
      "links": [
        {
          "original": "[[North->Meteoric Desert]]",
          "label": "North",
          "newPassage": "Meteoric Desert",
          "pid": "124",
          "selection": "1"
        },
        {
          "original": "[[East->Meteor Crater]]",
          "label": "East",
          "newPassage": "Meteor Crater",
          "pid": "123",
          "selection": "2"
        },
        {
          "original": "[[South->Red Park]]",
          "label": "South",
          "newPassage": "Red Park",
          "pid": "120",
          "selection": "3"
        }
      ],
      "cleanText": "The ground that you are standing on can be easily noticed as unterraformed. The artificial grass has been torn and is no longer in this place. The unterraformed desert continues north. The red park is directly south of here."
    },
    {
      "name": "Artificial Flatlands",
      "combatEncounter": {
					"name":"Device Snake",
					"hp": 3,
					"damage": 2,
					"attacks":["ChargeL","ChargeR","Block"]},
      "tags": "area",
      "pid": "122",
      "text": "You are standing on flat, grassy land. The grass is entirely artificial. The now-destroyed snake's parts lay strewn about. The red park is to the west.\n\n[[North->Meteor Crater]]\n[[West->Red Park]]",
      "links": [
        {
          "original": "[[North->Meteor Crater]]",
          "label": "North",
          "newPassage": "Meteor Crater",
          "pid": "123",
          "selection": "1"
        },
        {
          "original": "[[West->Red Park]]",
          "label": "West",
          "newPassage": "Red Park",
          "pid": "120",
          "selection": "2"
        }
      ],
      "cleanText": "You are standing on flat, grassy land. The grass is entirely artificial. The now-destroyed snake's parts lay strewn about. The red park is to the west."
    },
    {
      "name": "Meteor Crater",
      "tags": "area",
      "pid": "123",
      "text": "A huge crater is located here. To the north is the manmade beach. The Northern Great Pillar Gate is located to your east. \n\n[[North->Artificial Beach West]]\n[[East->Northern Great Pillar Gate]]\n[[South->Artificial Flatlands]]\n[[West->Unterraformed Meteor]]",
      "links": [
        {
          "original": "[[North->Artificial Beach West]]",
          "label": "North",
          "newPassage": "Artificial Beach West",
          "pid": "126",
          "selection": "1"
        },
        {
          "original": "[[East->Northern Great Pillar Gate]]",
          "label": "East",
          "newPassage": "Northern Great Pillar Gate",
          "pid": "128",
          "selection": "2"
        },
        {
          "original": "[[South->Artificial Flatlands]]",
          "label": "South",
          "newPassage": "Artificial Flatlands",
          "pid": "122",
          "selection": "3"
        },
        {
          "original": "[[West->Unterraformed Meteor]]",
          "label": "West",
          "newPassage": "Unterraformed Meteor",
          "pid": "121",
          "selection": "4"
        }
      ],
      "cleanText": "A huge crater is located here. To the north is the manmade beach. The Northern Great Pillar Gate is located to your east."
    },
    {
      "name": "Meteoric Desert",
      "tags": "area",
      "pid": "124",
      "text": "This place looks completely untouched. There are no signs of terraforming. The northern city looms above the desert environment. The desert turns into a manmade beach eastwards and continues south.\n\n[[North->City District I]]\n[[East->Artificial Beach West]]\n[[South->Unterraformed Meteor]]\n[[West->Violet Park]]",
      "links": [
        {
          "original": "[[North->City District I]]",
          "label": "North",
          "newPassage": "City District I",
          "pid": "125",
          "selection": "1"
        },
        {
          "original": "[[East->Artificial Beach West]]",
          "label": "East",
          "newPassage": "Artificial Beach West",
          "pid": "126",
          "selection": "2"
        },
        {
          "original": "[[South->Unterraformed Meteor]]",
          "label": "South",
          "newPassage": "Unterraformed Meteor",
          "pid": "121",
          "selection": "3"
        },
        {
          "original": "[[West->Violet Park]]",
          "label": "West",
          "newPassage": "Violet Park",
          "pid": "127",
          "selection": "4"
        }
      ],
      "cleanText": "This place looks completely untouched. There are no signs of terraforming. The northern city looms above the desert environment. The desert turns into a manmade beach eastwards and continues south."
    },
    {
      "name": "City District I",
      "tags": "area",
      "pid": "125",
      "text": "An abandoned neon city. It continues west.\n\n[[South->Meteoric Desert]]\n[[West->City District II]]",
      "links": [
        {
          "original": "[[South->Meteoric Desert]]",
          "label": "South",
          "newPassage": "Meteoric Desert",
          "pid": "124",
          "selection": "1"
        },
        {
          "original": "[[West->City District II]]",
          "label": "West",
          "newPassage": "City District II",
          "pid": "129",
          "selection": "2"
        }
      ],
      "cleanText": "An abandoned neon city. It continues west."
    },
    {
      "name": "Artificial Beach West",
      "takeItem":"Cocofruit",
      "tags": "area",
      "pid": "126",
      "text": "A manmade beach. The northern lake is very calming. There is a small tree with a cocofruit on it. To the south is a huge crater. The beach continues east.\n\n[[East->Artificial Beach Center]]\n[[South->Meteor Crater]]\n[[West->Meteoric Desert]]",
      "links": [
        {
          "original": "[[East->Artificial Beach Center]]",
          "label": "East",
          "newPassage": "Artificial Beach Center",
          "pid": "130",
          "selection": "1"
        },
        {
          "original": "[[South->Meteor Crater]]",
          "label": "South",
          "newPassage": "Meteor Crater",
          "pid": "123",
          "selection": "2"
        },
        {
          "original": "[[West->Meteoric Desert]]",
          "label": "West",
          "newPassage": "Meteoric Desert",
          "pid": "124",
          "selection": "3"
        }
      ],
      "cleanText": "A manmade beach. The northern lake is very calming. There is a small tree with a cocofruit on it. To the south is a huge crater. The beach continues east."
    },
    {
      "name": "Violet Park",
      "tags": "area",
      "pid": "127",
      "text": "An old park with many blinking purple lights. Some of the lights are still working, however most are broken. The meteor desert is to the east, and the abandoned city is to the north..\n\n[[North->City District II]]\n[[East->Meteoric Desert]]",
      "links": [
        {
          "original": "[[North->City District II]]",
          "label": "North",
          "newPassage": "City District II",
          "pid": "129",
          "selection": "1"
        },
        {
          "original": "[[East->Meteoric Desert]]",
          "label": "East",
          "newPassage": "Meteoric Desert",
          "pid": "124",
          "selection": "2"
        }
      ],
      "cleanText": "An old park with many blinking purple lights. Some of the lights are still working, however most are broken. The meteor desert is to the east, and the abandoned city is to the north.."
    },
    {
      "name": "Northern Great Pillar Gate",
      "tags": "area",
      "pid": "128",
      "text": "You step into the gate leading to the northern part of the Great Pillar. The manmade beach is north of here. A crater falls west. A path leads to the east.\n\n[[North->Artificial Beach Center]]\n[[East->Looming Wall]]\n[[South->North Pillar Lore]]\n[[West->Meteor Crater]]",
      "links": [
        {
          "original": "[[North->Artificial Beach Center]]",
          "label": "North",
          "newPassage": "Artificial Beach Center",
          "pid": "130",
          "selection": "1"
        },
        {
          "original": "[[East->Looming Wall]]",
          "label": "East",
          "newPassage": "Looming Wall",
          "pid": "131",
          "selection": "2"
        },
        {
          "original": "[[South->North Pillar Lore]]",
          "label": "South",
          "newPassage": "North Pillar Lore",
          "pid": "214",
          "selection": "3"
        },
        {
          "original": "[[West->Meteor Crater]]",
          "label": "West",
          "newPassage": "Meteor Crater",
          "pid": "123",
          "selection": "4"
        }
      ],
      "cleanText": "You step into the gate leading to the northern part of the Great Pillar. The manmade beach is north of here. A crater falls west. A path leads to the east."
    },
    {
      "name": "City District II",
      "combatEncounter": {
					"name":"Mecha Crane",
					"hp": 7,
					"damage": 4,
					"attacks":["ChargeL","ChargeR","Charge"]},
      "tags": "area",
      "pid": "129",
      "text": "An abandoned neon city. It continues east. The mecha crane is destroyed here. The ticket dispenser is to the west.\n\n[[East->City District I]]\n[[South->Violet Park]]\n[[West->Switch E]]",
      "links": [
        {
          "original": "[[East->City District I]]",
          "label": "East",
          "newPassage": "City District I",
          "pid": "125",
          "selection": "1"
        },
        {
          "original": "[[South->Violet Park]]",
          "label": "South",
          "newPassage": "Violet Park",
          "pid": "127",
          "selection": "2"
        },
        {
          "original": "[[West->Switch E]]",
          "label": "West",
          "newPassage": "Switch E",
          "pid": "132",
          "selection": "3"
        }
      ],
      "cleanText": "An abandoned neon city. It continues east. The mecha crane is destroyed here. The ticket dispenser is to the west."
    },
    {
      "name": "Artificial Beach Center",
      "tags": "area",
      "pid": "130",
      "text": "A manmade beach. There is a quaint pier facing north. The Great Pillar is south from here. The beach continues east and west.\n\n[[East->Artificial Beach East]]\n[[South->Northern Great Pillar Gate]]\n[[West->Artificial Beach West]]",
      "links": [
        {
          "original": "[[East->Artificial Beach East]]",
          "label": "East",
          "newPassage": "Artificial Beach East",
          "pid": "133",
          "selection": "1"
        },
        {
          "original": "[[South->Northern Great Pillar Gate]]",
          "label": "South",
          "newPassage": "Northern Great Pillar Gate",
          "pid": "128",
          "selection": "2"
        },
        {
          "original": "[[West->Artificial Beach West]]",
          "label": "West",
          "newPassage": "Artificial Beach West",
          "pid": "126",
          "selection": "3"
        }
      ],
      "cleanText": "A manmade beach. There is a quaint pier facing north. The Great Pillar is south from here. The beach continues east and west."
    },
    {
      "name": "Looming Wall",
      "tags": "area",
      "pid": "131",
      "text": "An unpenetrable wall blocks your path to the south. It stretches from the Great Pillar to west to the eastern faculty. The blue park is directly to your east.\n\n[[North->Artificial Beach East]]\n[[East->Blue Park]]\n[[West->Northern Great Pillar Gate]]",
      "links": [
        {
          "original": "[[North->Artificial Beach East]]",
          "label": "North",
          "newPassage": "Artificial Beach East",
          "pid": "133",
          "selection": "1"
        },
        {
          "original": "[[East->Blue Park]]",
          "label": "East",
          "newPassage": "Blue Park",
          "pid": "134",
          "selection": "2"
        },
        {
          "original": "[[West->Northern Great Pillar Gate]]",
          "label": "West",
          "newPassage": "Northern Great Pillar Gate",
          "pid": "128",
          "selection": "3"
        }
      ],
      "cleanText": "An unpenetrable wall blocks your path to the south. It stretches from the Great Pillar to west to the eastern faculty. The blue park is directly to your east."
    },
    {
      "name": "Switch E",
      "takeItem":"E Ticket",
      "tags": "area",
      "pid": "132",
      "text": "A small part of the city with a special ticket. This ticket allows you to get past the Earth Gate.\n\n[[East->City District II]]",
      "links": [
        {
          "original": "[[East->City District II]]",
          "label": "East",
          "newPassage": "City District II",
          "pid": "129",
          "selection": "1"
        }
      ],
      "cleanText": "A small part of the city with a special ticket. This ticket allows you to get past the Earth Gate."
    },
    {
      "name": "Artificial Beach East",
      "tags": "area",
      "pid": "133",
      "text": "A manmade beach. The sand is not real and will not stick to you. There is a bridge to the east. The beach continues west.\n\n[[East->River Bridge]]\n[[South->Looming Wall]]\n[[West->Artificial Beach Center]]",
      "links": [
        {
          "original": "[[East->River Bridge]]",
          "label": "East",
          "newPassage": "River Bridge",
          "pid": "135",
          "selection": "1"
        },
        {
          "original": "[[South->Looming Wall]]",
          "label": "South",
          "newPassage": "Looming Wall",
          "pid": "131",
          "selection": "2"
        },
        {
          "original": "[[West->Artificial Beach Center]]",
          "label": "West",
          "newPassage": "Artificial Beach Center",
          "pid": "130",
          "selection": "3"
        }
      ],
      "cleanText": "A manmade beach. The sand is not real and will not stick to you. There is a bridge to the east. The beach continues west."
    },
    {
      "name": "Blue Park",
      "tags": "area",
      "pid": "134",
      "text": "A calm blue park that sits above a river. The northern river flows into the park from underneath. The river continues flowing directly underneath the southern wall.\n\n[[West->Looming Wall]]",
      "links": [
        {
          "original": "[[West->Looming Wall]]",
          "label": "West",
          "newPassage": "Looming Wall",
          "pid": "131",
          "selection": "1"
        }
      ],
      "cleanText": "A calm blue park that sits above a river. The northern river flows into the park from underneath. The river continues flowing directly underneath the southern wall."
    },
    {
      "name": "River Bridge",
      "tags": "area",
      "pid": "135",
      "text": "You are walking on a small bridge connecting the western beach. The river underneath the bridge begins just north of here, and flows south past the bridge. There is a small passageway just east of the bridge.\n[[East->Sneaky Passageway]]\n[[West->Artificial Beach East]]",
      "links": [
        {
          "original": "[[East->Sneaky Passageway]]",
          "label": "East",
          "newPassage": "Sneaky Passageway",
          "pid": "136",
          "selection": "1"
        },
        {
          "original": "[[West->Artificial Beach East]]",
          "label": "West",
          "newPassage": "Artificial Beach East",
          "pid": "133",
          "selection": "2"
        }
      ],
      "cleanText": "You are walking on a small bridge connecting the western beach. The river underneath the bridge begins just north of here, and flows south past the bridge. There is a small passageway just east of the bridge."
    },
    {
      "name": "Sneaky Passageway",
      "tags": "area",
      "pid": "136",
      "text": "You are in a sneaky passageway connecting to the western bridge. The passageway winds north.\n\n[[North->Meteor Wall]]\n[[West->River Bridge]]",
      "links": [
        {
          "original": "[[North->Meteor Wall]]",
          "label": "North",
          "newPassage": "Meteor Wall",
          "pid": "137",
          "selection": "1"
        },
        {
          "original": "[[West->River Bridge]]",
          "label": "West",
          "newPassage": "River Bridge",
          "pid": "135",
          "selection": "2"
        }
      ],
      "cleanText": "You are in a sneaky passageway connecting to the western bridge. The passageway winds north."
    },
    {
      "name": "Meteor Wall",
      "tags": "area",
      "pid": "137",
      "text": "You sneak around to the north wall. The passageway comes from the south and ends east. You can tell that the northern wall has not been terraformed.\n\n[[East->Shadowy Corner]]\n[[South->Sneaky Passageway]]",
      "links": [
        {
          "original": "[[East->Shadowy Corner]]",
          "label": "East",
          "newPassage": "Shadowy Corner",
          "pid": "138",
          "selection": "1"
        },
        {
          "original": "[[South->Sneaky Passageway]]",
          "label": "South",
          "newPassage": "Sneaky Passageway",
          "pid": "136",
          "selection": "2"
        }
      ],
      "cleanText": "You sneak around to the north wall. The passageway comes from the south and ends east. You can tell that the northern wall has not been terraformed."
    },
    {
      "name": "Shadowy Corner",
      "combatEncounter": {
					"name":"Shadowy Hand",
					"hp": 1,
					"damage": 10,
					"attacks":["AttackL"]},
	    "score": 20,
      "tags": "area",
      "pid": "138",
      "text": "A shadowy corner. The shadowy hand that had previously fought you is gone. There are no traces. The only exit is west.\n\n[[West->Meteor Wall]]",
      "links": [
        {
          "original": "[[West->Meteor Wall]]",
          "label": "West",
          "newPassage": "Meteor Wall",
          "pid": "137",
          "selection": "1"
        }
      ],
      "cleanText": "A shadowy corner. The shadowy hand that had previously fought you is gone. There are no traces. The only exit is west."
    },
    {
      "name": "Desert Sands",
      "tags": "area",
      "pid": "139",
      "text": "An artificial desert full of sand. North leads to the Earth gate. East leads further into the desert.\n\n[[North->Earth Gate]]\n[[East->Desert Dunes]]",
      "links": [
        {
          "original": "[[North->Earth Gate]]",
          "label": "North",
          "newPassage": "Earth Gate",
          "pid": "119",
          "selection": "1"
        },
        {
          "original": "[[East->Desert Dunes]]",
          "label": "East",
          "newPassage": "Desert Dunes",
          "pid": "140",
          "selection": "2"
        }
      ],
      "cleanText": "An artificial desert full of sand. North leads to the Earth gate. East leads further into the desert."
    },
    {
      "name": "Desert Dunes",
      "tags": "area",
      "pid": "140",
      "text": "Part of the artificial desert. The dunes make it difficult to traverse. North leads to a small oasis. East leads to the Southern Great Pillar Gate.\n\n[[North->Cocofruit Corner]]\n[[East->Southern Great Pillar Gate]]\n[[West->Desert Sands]]",
      "links": [
        {
          "original": "[[North->Cocofruit Corner]]",
          "label": "North",
          "newPassage": "Cocofruit Corner",
          "pid": "141",
          "selection": "1"
        },
        {
          "original": "[[East->Southern Great Pillar Gate]]",
          "label": "East",
          "newPassage": "Southern Great Pillar Gate",
          "pid": "142",
          "selection": "2"
        },
        {
          "original": "[[West->Desert Sands]]",
          "label": "West",
          "newPassage": "Desert Sands",
          "pid": "139",
          "selection": "3"
        }
      ],
      "cleanText": "Part of the artificial desert. The dunes make it difficult to traverse. North leads to a small oasis. East leads to the Southern Great Pillar Gate."
    },
    {
      "name": "Cocofruit Corner",
      "takeItem":"Cocofruit",
      "tags": "area",
      "pid": "141",
      "text": "A small oasis in the corner of the desert with a cocofruit tree. The desert continues south.\n\n[[South->Desert Dunes]]",
      "links": [
        {
          "original": "[[South->Desert Dunes]]",
          "label": "South",
          "newPassage": "Desert Dunes",
          "pid": "140",
          "selection": "1"
        }
      ],
      "cleanText": "A small oasis in the corner of the desert with a cocofruit tree. The desert continues south."
    },
    {
      "name": "Southern Great Pillar Gate",
      "tags": "area",
      "pid": "142",
      "text": "You arrive at the Southern Gate Pillar Gate. North leads into the pillar. East leads to the artificial snowland, whereas west leads into the artificial desert.\n\n[[North->South Pillar Lore]]\n[[East->Artificial Snowland]]\n[[West->Desert Dunes]]",
      "links": [
        {
          "original": "[[North->South Pillar Lore]]",
          "label": "North",
          "newPassage": "South Pillar Lore",
          "pid": "215",
          "selection": "1"
        },
        {
          "original": "[[East->Artificial Snowland]]",
          "label": "East",
          "newPassage": "Artificial Snowland",
          "pid": "143",
          "selection": "2"
        },
        {
          "original": "[[West->Desert Dunes]]",
          "label": "West",
          "newPassage": "Desert Dunes",
          "pid": "140",
          "selection": "3"
        }
      ],
      "cleanText": "You arrive at the Southern Gate Pillar Gate. North leads into the pillar. East leads to the artificial snowland, whereas west leads into the artificial desert."
    },
    {
      "name": "Artificial Snowland",
      "tags": "area",
      "pid": "143",
      "text": "An artificial snowland. It looks like it is a frozen wonderland, however the snow isn't real. It isn't cold either. West leads to the Great Pillar. A frozen pond is visible to the north.\n\n[[North->Frozen Pond]]\n[[West->Southern Great Pillar Gate]]",
      "links": [
        {
          "original": "[[North->Frozen Pond]]",
          "label": "North",
          "newPassage": "Frozen Pond",
          "pid": "144",
          "selection": "1"
        },
        {
          "original": "[[West->Southern Great Pillar Gate]]",
          "label": "West",
          "newPassage": "Southern Great Pillar Gate",
          "pid": "142",
          "selection": "2"
        }
      ],
      "cleanText": "An artificial snowland. It looks like it is a frozen wonderland, however the snow isn't real. It isn't cold either. West leads to the Great Pillar. A frozen pond is visible to the north."
    },
    {
      "name": "Frozen Pond",
      "takeItem":"Fish",
      "tags": "area",
      "pid": "144",
      "text": "A frozen pond is visible here. A weird type of fish is swimming around in it. To the east, the yellow park is visible.\n\n[[East->Yellow Park]]\n[[South->Artificial Snowland]]",
      "links": [
        {
          "original": "[[East->Yellow Park]]",
          "label": "East",
          "newPassage": "Yellow Park",
          "pid": "145",
          "selection": "1"
        },
        {
          "original": "[[South->Artificial Snowland]]",
          "label": "South",
          "newPassage": "Artificial Snowland",
          "pid": "143",
          "selection": "2"
        }
      ],
      "cleanText": "A frozen pond is visible here. A weird type of fish is swimming around in it. To the east, the yellow park is visible."
    },
    {
      "name": "Yellow Park",
      "tags": "area",
      "pid": "145",
      "text": "This park is surrounded by pretty gardens. A frozen pond can be seen to the west. The Eastern Great Pillar Great is directly north.\n\n[[North->Eastern Great Pillar Gate]]\n[[West->Frozen Pond]]",
      "links": [
        {
          "original": "[[North->Eastern Great Pillar Gate]]",
          "label": "North",
          "newPassage": "Eastern Great Pillar Gate",
          "pid": "146",
          "selection": "1"
        },
        {
          "original": "[[West->Frozen Pond]]",
          "label": "West",
          "newPassage": "Frozen Pond",
          "pid": "144",
          "selection": "2"
        }
      ],
      "cleanText": "This park is surrounded by pretty gardens. A frozen pond can be seen to the west. The Eastern Great Pillar Great is directly north."
    },
    {
      "name": "Eastern Great Pillar Gate",
      "tags": "area",
      "pid": "146",
      "text": "You finally arrive at the Eastern Great Pillar Gate. Directly west leads into the pillar. Directly east, however, leads into the Emergency Faculty which houses the Emergency Button you are looking for.\n\n[[East->Emergency Lock]]\n[[South->Yellow Park]]\n[[West->East Pillar Lore]]",
      "links": [
        {
          "original": "[[East->Emergency Lock]]",
          "label": "East",
          "newPassage": "Emergency Lock",
          "pid": "147",
          "selection": "1"
        },
        {
          "original": "[[South->Yellow Park]]",
          "label": "South",
          "newPassage": "Yellow Park",
          "pid": "145",
          "selection": "2"
        },
        {
          "original": "[[West->East Pillar Lore]]",
          "label": "West",
          "newPassage": "East Pillar Lore",
          "pid": "216",
          "selection": "3"
        }
      ],
      "cleanText": "You finally arrive at the Eastern Great Pillar Gate. Directly west leads into the pillar. Directly east, however, leads into the Emergency Faculty which houses the Emergency Button you are looking for."
    },
    {
      "name": "Emergency Lock",
      "tags": "notext",
      "pid": "147",
      "text": "FInally, you are at the Emergency Faculty. In here contains the only hope for your people. You scan your identification card on the emergency lock and prepare to enter into the faculty.\n\n[[East->Emergency Entrance]]",
      "links": [
        {
          "original": "[[East->Emergency Entrance]]",
          "label": "East",
          "newPassage": "Emergency Entrance",
          "pid": "148",
          "selection": "1"
        }
      ],
      "cleanText": "FInally, you are at the Emergency Faculty. In here contains the only hope for your people. You scan your identification card on the emergency lock and prepare to enter into the faculty."
    },
    {
      "name": "Emergency Entrance",
	  "respawn":"1",
      "tags": "area",
      "pid": "148",
      "text": "The entrance to the emergency faculty. There is no longer any going back. You must save your people.\n\n[[East->Emergency Elevator F1]]",
      "links": [
        {
          "original": "[[East->Emergency Elevator F1]]",
          "label": "East",
          "newPassage": "Emergency Elevator F1",
          "pid": "149",
          "selection": "1"
        }
      ],
      "cleanText": "The entrance to the emergency faculty. There is no longer any going back. You must save your people."
    },
    {
      "name": "Emergency Elevator F1",
      "tags": "area",
      "pid": "149",
      "text": "The elevator. It can go down.\n\n[[West->Emergency Entrance]]\n[[Down->Emergency Elevator F2]]",
      "links": [
        {
          "original": "[[West->Emergency Entrance]]",
          "label": "West",
          "newPassage": "Emergency Entrance",
          "pid": "148",
          "selection": "1"
        },
        {
          "original": "[[Down->Emergency Elevator F2]]",
          "label": "Down",
          "newPassage": "Emergency Elevator F2",
          "pid": "217",
          "selection": "2"
        }
      ],
      "cleanText": "The elevator. It can go down."
    },
    {
      "name": "Emergency Elevator F5B",
      "tags": "area",
      "pid": "150",
      "text": "You step out into the fifth floor. A long hallway leads east.\n\n[[East->Emergency Hall I F5]]",
      "links": [
        {
          "original": "[[East->Emergency Hall I F5]]",
          "label": "East",
          "newPassage": "Emergency Hall I F5",
          "pid": "151",
          "selection": "1"
        }
      ],
      "cleanText": "You step out into the fifth floor. A long hallway leads east."
    },
    {
      "name": "Emergency Hall I F5",
      "tags": "area",
      "pid": "151",
      "text": "The fifth floor hallway. It leads east.\n\n[[East->Emergency Hall II F5]]\n[[West->Emergency Elevator F5B]]",
      "links": [
        {
          "original": "[[East->Emergency Hall II F5]]",
          "label": "East",
          "newPassage": "Emergency Hall II F5",
          "pid": "152",
          "selection": "1"
        },
        {
          "original": "[[West->Emergency Elevator F5B]]",
          "label": "West",
          "newPassage": "Emergency Elevator F5B",
          "pid": "150",
          "selection": "2"
        }
      ],
      "cleanText": "The fifth floor hallway. It leads east."
    },
    {
      "name": "Emergency Hall II F5",
      "tags": "area",
      "pid": "152",
      "text": "A defensebot is blocking your way east. It looks strong, but you must disable it.\n\n[[East->Emergency Hall III F5]]\n[[West->Emergency Hall I F5]]",
      "links": [
        {
          "original": "[[East->Emergency Hall III F5]]",
          "label": "East",
          "newPassage": "Emergency Hall III F5",
          "pid": "153",
          "selection": "1"
        },
        {
          "original": "[[West->Emergency Hall I F5]]",
          "label": "West",
          "newPassage": "Emergency Hall I F5",
          "pid": "151",
          "selection": "2"
        }
      ],
      "cleanText": "A defensebot is blocking your way east. It looks strong, but you must disable it."
    },
    {
      "name": "Emergency Hall III F5",
      "combatEncounter": {
					"name":"Ultimate Defenderbot",
					"hp": 15,
					"damage": 3,
					"attacks":["AttackR","Block","ChargeR","Charge","Pierce","Block"]},
      "tags": "area",
      "pid": "153",
      "text": "The defensebot has been disabled. Your goal is in the room directly east of you.\n\n[[East->Emergency Button I]]",
      "links": [
        {
          "original": "[[East->Emergency Button I]]",
          "label": "East",
          "newPassage": "Emergency Button I",
          "pid": "154",
          "selection": "1"
        }
      ],
      "cleanText": "The defensebot has been disabled. Your goal is in the room directly east of you."
    },
    {
      "name": "Emergency Button I",
      "tags": "automatic",
      "speed":4,
      "pid": "154",
      "text": "You step up to the emergency button you have been seeking. Pull out your identification card, and scan it...\n\n[[Auto->Emergency Button II]]",
      "links": [
        {
          "original": "[[Auto->Emergency Button II]]",
          "label": "Auto",
          "newPassage": "Emergency Button II",
          "pid": "221",
          "selection": "1"
        }
      ],
      "cleanText": "You step up to the emergency button you have been seeking. Pull out your identification card, and scan it..."
    },
    {
      "name": "Intro 2",
      "tags": "notext",
      "pid": "155",
      "text": "This tale has existed since before we adopted the idea of language.\nFor the sake of story, this tale has been deciphered and translated into language.\nWe'll focus on a human called Mesompa who lived with a tribe as a hunter, as did most of the men from his era.\n[[Continue->Fruma Stede Dialogue I]]",
      "links": [
        {
          "original": "[[Continue->Fruma Stede Dialogue I]]",
          "label": "Continue",
          "newPassage": "Fruma Stede Dialogue I",
          "pid": "65",
          "selection": "1"
        }
      ],
      "cleanText": "This tale has existed since before we adopted the idea of language.\nFor the sake of story, this tale has been deciphered and translated into language.\nWe'll focus on a human called Mesompa who lived with a tribe as a hunter, as did most of the men from his era."
    },
    {
      "name": "Help",
      "tags": "return",
      "pid": "156",
      "text": "This is a long title where you can explore several environments using text. In order to progress, you must creatively make use of these commands:\n'N' - Attempts to go North\n'E' - Attempts to go East\n'S' - Attempts to go South\n'W' - Attempts to go West\n'U' - Attempts to go Up\n'D'' - Attempts to go Down\n'take' - Attempts to pick up an item if there is one\n'eat' - Allows you to eat food from your inventory\n'inv' - Opens your inventory\n'quit' - Exits the game\n'help' - Brings up this information from anywhere",
      "links": [],
      "cleanText": "This is a long title where you can explore several environments using text. In order to progress, you must creatively make use of these commands:\n'N' - Attempts to go North\n'E' - Attempts to go East\n'S' - Attempts to go South\n'W' - Attempts to go West\n'U' - Attempts to go Up\n'D'' - Attempts to go Down\n'take' - Attempts to pick up an item if there is one\n'eat' - Allows you to eat food from your inventory\n'inv' - Opens your inventory\n'quit' - Exits the game\n'help' - Brings up this information from anywhere"
    },
    {
      "name": "BCavewall",
      "tags": "return",
      "pid": "157",
      "text": "It is impossible to go this way. The cave's cold wall blocks your path.",
      "links": [],
      "cleanText": "It is impossible to go this way. The cave's cold wall blocks your path."
    },
    {
      "name": "BFloor",
      "tags": "return",
      "pid": "158",
      "text": "It is impossible to go down. The ground is solid.",
      "links": [],
      "cleanText": "It is impossible to go down. The ground is solid."
    },
    {
      "name": "BAir",
      "tags": "return",
      "pid": "159",
      "text": "It is impossible to go up. There is nothing above.",
      "links": [],
      "cleanText": "It is impossible to go up. There is nothing above."
    },
    {
      "name": "BCeiling",
      "tags": "return",
      "pid": "160",
      "text": "It is impossible to go up.  The ceiling is impassable.",
      "links": [],
      "cleanText": "It is impossible to go up.  The ceiling is impassable."
    },
    {
      "name": "BLand",
      "tags": "return",
      "pid": "161",
      "text": "It is impossible to go up. The land above is too far away.",
      "links": [],
      "cleanText": "It is impossible to go up. The land above is too far away."
    },
    {
      "name": "BCliffwall",
      "tags": "return",
      "pid": "162",
      "text": "It is impossible to go this way. The cliff's wall is too steep.",
      "links": [],
      "cleanText": "It is impossible to go this way. The cliff's wall is too steep."
    },
    {
      "name": "BFall",
      "tags": "return",
      "pid": "163",
      "text": "It is impossible to go this way. The fall is too dangerous to risk.",
      "links": [],
      "cleanText": "It is impossible to go this way. The fall is too dangerous to risk."
    },
    {
      "name": "BForest",
      "tags": "return",
      "pid": "164",
      "text": "It is impossible to go this way. The forest is too dense.",
      "links": [],
      "cleanText": "It is impossible to go this way. The forest is too dense."
    },
    {
      "name": "BTree",
      "tags": "return",
      "pid": "165",
      "text": "It is impossible to go up. The trees are too difficult for you to climb.",
      "links": [],
      "cleanText": "It is impossible to go up. The trees are too difficult for you to climb."
    },
    {
      "name": "BMountain",
      "tags": "return",
      "pid": "166",
      "text": "It is impossible to go this way. Impassable mountains block your path.",
      "links": [],
      "cleanText": "It is impossible to go this way. Impassable mountains block your path."
    },
    {
      "name": "BHill",
      "tags": "return",
      "pid": "167",
      "text": "It is impossible to go this way. The hill is at an almost vertical incline.",
      "links": [],
      "cleanText": "It is impossible to go this way. The hill is at an almost vertical incline."
    },
    {
      "name": "BLake",
      "tags": "return",
      "pid": "168",
      "text": "It is impossible to go this way. The lake is too deep to cross.",
      "links": [],
      "cleanText": "It is impossible to go this way. The lake is too deep to cross."
    },
    {
      "name": "Fruma Stede Dialogue II",
      "tags": "automatic",
      "speed":3,
      "pid": "169",
      "text": "Mesompa: There is something in the air. See? It looks like a massive beast. It is right there.\n\n[[Auto->Fruma Stede Dialogue III]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue III]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue III",
          "pid": "170",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: There is something in the air. See? It looks like a massive beast. It is right there."
    },
    {
      "name": "Fruma Stede Dialogue III",
      "tags": "automatic",
      "speed":1,
      "pid": "170",
      "text": "Garuna: What? In the air?\n\n[[Auto->Fruma Stede Dialogue IV]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue IV]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue IV",
          "pid": "171",
          "selection": "1"
        }
      ],
      "cleanText": "Garuna: What? In the air?"
    },
    {
      "name": "Fruma Stede Dialogue IV",
      "tags": "automatic",
      "speed":2,
      "pid": "171",
      "text": "Jakano, the Brute: Did'y hit yur head or somethin'? Nuthin' there.\n\n[[Auto->Fruma Stede Dialogue V]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue V]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue V",
          "pid": "172",
          "selection": "1"
        }
      ],
      "cleanText": "Jakano, the Brute: Did'y hit yur head or somethin'? Nuthin' there."
    },
    {
      "name": "Fruma Stede Dialogue V",
      "tags": "automatic",
      "speed":3,
      "pid": "172",
      "text": "Mesompa: I don't know what kind of beast it is, but it looks far away.\n\n[[Auto->Fruma Stede Dialogue VI]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue VI]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue VI",
          "pid": "173",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: I don't know what kind of beast it is, but it looks far away."
    },
    {
      "name": "Fruma Stede Dialogue VI",
      "tags": "automatic",
      "speed":3,
      "pid": "173",
      "text": "Garuna: ...A beast that big, in the air? You really think so?\n\n[[Auto->Fruma Stede Dialogue VII]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue VII]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue VII",
          "pid": "174",
          "selection": "1"
        }
      ],
      "cleanText": "Garuna: ...A beast that big, in the air? You really think so?"
    },
    {
      "name": "Fruma Stede Dialogue VII",
      "tags": "automatic",
      "speed":4,
      "pid": "174",
      "text": "Jakano: Ar'ght then. Hunt this \"beast.\" If it's that big, y'gotta feast on it.\n\n[[Auto->Fruma Stede Dialogue VIII]]",
      "links": [
        {
          "original": "[[Auto->Fruma Stede Dialogue VIII]]",
          "label": "Auto",
          "newPassage": "Fruma Stede Dialogue VIII",
          "pid": "175",
          "selection": "1"
        }
      ],
      "cleanText": "Jakano: Ar'ght then. Hunt this \"beast.\" If it's that big, y'gotta feast on it."
    },
    {
      "name": "Fruma Stede Dialogue VIII",
      "tags": "automatic",
      "speed":6,
      "pid": "175",
      "text": "Mesompa: A challenge... Very well, I will bring that beast to the ground. Count on it.\n\n[[Auto->Intro 3]]",
      "links": [
        {
          "original": "[[Auto->Intro 3]]",
          "label": "Auto",
          "newPassage": "Intro 3",
          "pid": "176",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: A challenge... Very well, I will bring that beast to the ground. Count on it."
    },
    {
      "name": "Intro 3",
      "tags": "notext",
      "pid": "176",
      "text": "And so, the hunter Mesompa set out from the camp to find the \"beast\" in the air. He doesn't realize, however, what it really was that he saw.\n\nIf you need help with commands, remember to type 'help'\n\n[[Continue->Fruma Stede]]",
      "links": [
        {
          "original": "[[Continue->Fruma Stede]]",
          "label": "Continue",
          "newPassage": "Fruma Stede",
          "pid": "2",
          "selection": "1"
        }
      ],
      "cleanText": "And so, the hunter Mesompa set out from the camp to find the \"beast\" in the air. He doesn't realize, however, what it really was that he saw.\n\nIf you need help with commands, remember to type 'help'"
    },
    {
      "name": "Raft Crafting II",
      "tags": "automatic",
      "speed":5,
      "pid": "177",
      "text": "On the stump, you carve out a raft from the Greenheart wood using the rex fang. You attach the sturdy stick to help guide it through the water.\n\n[[Auto->Raft Crafting III]]",
      "links": [
        {
          "original": "[[Auto->Raft Crafting III]]",
          "label": "Auto",
          "newPassage": "Raft Crafting III",
          "pid": "179",
          "selection": "1"
        }
      ],
      "cleanText": "On the stump, you carve out a raft from the Greenheart wood using the rex fang. You attach the sturdy stick to help guide it through the water."
    },
    {
      "name": "BUnneeded",
      "tags": "return",
      "pid": "178",
      "text": "There is no reason to go back this way.",
      "links": [],
      "cleanText": "There is no reason to go back this way."
    },
    {
      "name": "Raft Crafting III",
      "tags": "automatic",
      "speed":3,
      "pid": "179",
      "text": "Mesompa: There we go! This should cross the river. Time to head back to the shoreline...\n\n[[Auto->Riverside Shore]]",
      "links": [
        {
          "original": "[[Auto->Riverside Shore]]",
          "label": "Auto",
          "newPassage": "Riverside Shore",
          "pid": "22",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: There we go! This should cross the river. Time to head back to the shoreline..."
    },
    {
      "name": "Awaken I",
      "tags": "automatic",
      "speed":3,
      "pid": "180",
      "text": "...Eventually you awaken on the beach.\n\n[[Auto->Awaken II]]",
      "links": [
        {
          "original": "[[Auto->Awaken II]]",
          "label": "Auto",
          "newPassage": "Awaken II",
          "pid": "181",
          "selection": "1"
        }
      ],
      "cleanText": "...Eventually you awaken on the beach."
    },
    {
      "name": "Awaken II",
      "tags": "automatic",
      "speed":6,
      "pid": "181",
      "text": "Mesompa: Well, I guess I need to figure out my surroundings..\n\n[[Auto->Wreckage Beach]].",
      "links": [
        {
          "original": "[[Auto->Wreckage Beach]]",
          "label": "Auto",
          "newPassage": "Wreckage Beach",
          "pid": "34",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: Well, I guess I need to figure out my surroundings..\n\n."
    },
    {
      "name": "Geble Stow Dialogue I",
      "tags": "automatic",
      "speed":2,
      "pid": "182",
      "text": "You find yourself in a new hunter camp that you have not seen before.\n\n[[Auto->Geble Stow Dialogue II]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue II]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue II",
          "pid": "183",
          "selection": "1"
        }
      ],
      "cleanText": "You find yourself in a new hunter camp that you have not seen before."
    },
    {
      "name": "Geble Stow Dialogue II",
      "tags": "automatic",
      "speed":2,
      "pid": "183",
      "text": "Gronku, the Gatekeeper: This new person. What person want?\n\n[[Auto->Geble Stow Dialogue III]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue III]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue III",
          "pid": "184",
          "selection": "1"
        }
      ],
      "cleanText": "Gronku, the Gatekeeper: This new person. What person want?"
    },
    {
      "name": "Geble Stow Dialogue III",
      "tags": "automatic",
      "pid": "184",
      "speed":4,
      "text": "Mesompa: Yes... I, uh, found myself washed ashore here. Have you seen that huge beast in the sky? Is there a good place to catch it.\n\n\n[[Auto->Geble Stow Dialogue IV]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue IV]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue IV",
          "pid": "185",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: Yes... I, uh, found myself washed ashore here. Have you seen that huge beast in the sky? Is there a good place to catch it."
    },
    {
      "name": "Geble Stow Dialogue IV",
      "tags": "automatic",
      "speed":4,
      "pid": "185",
      "text": "Gronku: \"Beast?' Yes. It getting bigger. We wonder why... Might get view from Scoria Summit. East of here. Through jungle.\n\n[[Auto->Geble Stow Dialogue V]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue V]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue V",
          "pid": "186",
          "selection": "1"
        }
      ],
      "cleanText": "Gronku: \"Beast?' Yes. It getting bigger. We wonder why... Might get view from Scoria Summit. East of here. Through jungle."
    },
    {
      "name": "Geble Stow Dialogue V",
      "tags": "automatic",
      "speed":2,
      "pid": "186",
      "text": "Mesompa: Thank you but... how do I get past the jungle? The vines are in the way.\n\n[[Auto->Geble Stow Dialogue VI]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue VI]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue VI",
          "pid": "187",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: Thank you but... how do I get past the jungle? The vines are in the way."
    },
    {
      "name": "Geble Stow Dialogue VI",
      "tags": "automatic",
      "speed":2,
      "pid": "187",
      "text": "Gronku: In cave west. Find Ilionite. Rare crystal. Sharp. Cut through vines.\n\n[[Auto->Geble Stow Dialogue VII]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow Dialogue VII]]",
          "label": "Auto",
          "newPassage": "Geble Stow Dialogue VII",
          "pid": "188",
          "selection": "1"
        }
      ],
      "cleanText": "Gronku: In cave west. Find Ilionite. Rare crystal. Sharp. Cut through vines."
    },
    {
      "name": "Geble Stow Dialogue VII",
      "tags": "automatic",
      "speed":6,
      "pid": "188",
      "text": "Thus Mesompa begun to search for Ilionite to reach Scoria Summit.\n\n[[Auto->Geble Stow East]]",
      "links": [
        {
          "original": "[[Auto->Geble Stow East]]",
          "label": "Auto",
          "newPassage": "Geble Stow East",
          "pid": "50",
          "selection": "1"
        }
      ],
      "cleanText": "Thus Mesompa begun to search for Ilionite to reach Scoria Summit."
    },
    {
      "name": "Part I Ending I",
      "tags": "automatic",
      "speed":2,
      "pid": "189",
      "text": "Mesompa: What... is that...?\n\n[[Part I Ending II]]",
      "links": [
        {
          "original": "[[Part I Ending II]]",
          "label": "Auto",
          "newPassage": "Part I Ending II",
          "pid": "190",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: What... is that...?"
    },
    {
      "name": "Part I Ending II",
      "tags": "automatic",
      "speed":3,
      "pid": "190",
      "text": "Mesompa looks out in an attempt to find the beast. However, what he sees instead is what looked like a large sun.\n\n[[Part I Ending III]]",
      "links": [
        {
          "original": "[[Part I Ending III]]",
          "label": "Auto",
          "newPassage": "Part I Ending III",
          "pid": "191",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa looks out in an attempt to find the beast. However, what he sees instead is what looked like a large sun."
    },
    {
      "name": "Part I Ending III",
      "tags": "automatic",
      "speed":2,
      "pid": "191",
      "text": "Mesompa: No...\n\n[[Part I Ending IV]]",
      "links": [
        {
          "original": "[[Part I Ending IV]]",
          "label": "Auto",
          "newPassage": "Part I Ending IV",
          "pid": "192",
          "selection": "1"
        }
      ],
      "cleanText": "Mesompa: No..."
    },
    {
      "name": "Part I Ending IV",
      "tags": "automatic",
      "speed":6,
      "pid": "192",
      "text": "The large sun was increasing in size at an exponentially increasing rate. It burned the sky and it continued to grow until...\n\n[[Part I Ending V]]",
      "links": [
        {
          "original": "[[Part I Ending V]]",
          "label": "Auto",
          "newPassage": "Part I Ending V",
          "pid": "193",
          "selection": "1"
        }
      ],
      "cleanText": "The large sun was increasing in size at an exponentially increasing rate. It burned the sky and it continued to grow until..."
    },
    {
      "name": "Part I Ending V",
      "tags": "notext",
      "pid": "193",
      "text": "The burning object landed. Its landing erased the very existence of the world as Mesompa's people knew it. Fruma Stede, Geble Stow, the beasts now known as dinosaurs, and even Mesompa himself all were instantaneously incinerated...\n\n[[Continue->Intermission]]",
      "links": [
        {
          "original": "[[Continue->Intermission]]",
          "label": "Continue",
          "newPassage": "Intermission",
          "pid": "84",
          "selection": "1"
        }
      ],
      "cleanText": "The burning object landed. Its landing erased the very existence of the world as Mesompa's people knew it. Fruma Stede, Geble Stow, the beasts now known as dinosaurs, and even Mesompa himself all were instantaneously incinerated..."
    },
    {
      "name": "2nd Intro",
      "tags": "automatic",
      "speed":1,
      "pid": "194",
      "text": "Two days prior...\n\n\n[[Auto->Elohim Dialogue I]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue I]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue I",
          "pid": "195",
          "selection": "1"
        }
      ],
      "cleanText": "Two days prior..."
    },
    {
      "name": "Elohim Dialogue I",
      "tags": "automatic",
      "speed":3,
      "pid": "195",
      "text": "Captain Macrose: Well. Good job on the F.T.L. Exit protocol today, everyone. We're almost there.\n\n\n[[Auto->Elohim Dialogue II]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue II]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue II",
          "pid": "196",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: Well. Good job on the F.T.L. Exit protocol today, everyone. We're almost there."
    },
    {
      "name": "Elohim Dialogue II",
      "tags": "automatic",
      "speed":3,
      "pid": "196",
      "text": "Secretary Celean: Finally. A new home for us. We're so close.\n\n[[Auto->Elohim Dialogue III]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue III]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue III",
          "pid": "197",
          "selection": "1"
        }
      ],
      "cleanText": "Secretary Celean: Finally. A new home for us. We are so close."
    },
    {
      "name": "Elohim Dialogue III",
      "tags": "automatic",
      "speed":6,
      "pid": "197",
      "text": "Captain Macrose: Yes. It should be coming into view soon. The planet our ancestors have named 'Earth'. A new hope for our people. The only inhabitable planet they were able to locate in their scan of 100 lightyears around our old home.\n\n[[Auto->Elohim Dialogue IV]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue IV]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue IV",
          "pid": "198",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: Yes. It should be coming into view soon. The planet our ancestors have named 'Earth'. A new hope for our people. The only inhabitable planet they were able to locate in their scan of 100 lightyears around our old home."
    },
    {
      "name": "Elohim Dialogue IV",
      "tags": "automatic",
      "speed":4,
      "pid": "198",
      "text": "Celean: Yes, captain. I'm sure our fathers would be proud. We're the third generation of staff aboard the Elohim. I'm... excited to see what life is like outside of the ship.\n\n[[Auto->Elohim Dialogue V]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue V]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue V",
          "pid": "199",
          "selection": "1"
        }
      ],
      "cleanText": "Celean: Yes, captain. I'm sure our fathers would be proud. We're the third generation of staff aboard the Elohim. I'm... excited to see what life is like outside of the ship."
    },
    {
      "name": "Elohim Dialogue V",
      "tags": "automatic",
      "speed":4,
      "pid": "199",
      "text": "Intercom: Bridge Pilot 13 reporting in. A critical issue has appeared.\n\n[[Auto->Elohim Dialogue VI]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue VI]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue VI",
          "pid": "200",
          "selection": "1"
        }
      ],
      "cleanText": "Intercom: Bridge Pilot 13 reporting in. A critical issue has appeared."
    },
    {
      "name": "Elohim Dialogue VI",
      "tags": "automatic",
      "speed":4,
      "pid": "200",
      "text": "Captain Macrose: A critical issue!? Deliver immediately!\n\n[[Auto->Elohim Dialogue VII]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue VII]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue VII",
          "pid": "201",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: A critical issue!? Deliver immediately!"
    },
    {
      "name": "Elohim Dialogue VII",
      "tags": "automatic",
      "speed":4,
      "pid": "201",
      "text": "Intercom, Bridge Pilot 13: The brake thrusters are not deploying! The Elohim cannot slow down!\n\n[[Auto->Elohim Dialogue VIII]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue VIII]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue VIII",
          "pid": "202",
          "selection": "1"
        }
      ],
      "cleanText": "Intercom, Bridge Pilot 13: The brake thrusters are not deploying! The Elohim cannot slow down!"
    },
    {
      "name": "Elohim Dialogue VIII",
      "tags": "automatic",
      "speed":5,
      "pid": "202",
      "text": "Intercom, Bridge Pilot 14: We've tried everything, captain. There is no physical damage, but they will not respond to anything!\n\n[[Auto->Elohim Dialogue IX]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue IX]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue IX",
          "pid": "203",
          "selection": "1"
        }
      ],
      "cleanText": "Intercom, Bridge Pilot 14: We've tried everything, captain. There is no physical damage, but they will not respond to anything!"
    },
    {
      "name": "Elohim Dialogue IX",
      "tags": "automatic",
      "speed":3,
      "pid": "203",
      "text": "Captain Macrose: ...Chief Bridge Engineer, report in now! Can we fix the connection?\n\n[[Auto->Elohim Dialogue X]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue X]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue X",
          "pid": "204",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: ...Chief Bridge Engineer, report in now! Can we fix the connection?"
    },
    {
      "name": "Elohim Dialogue X",
      "tags": "automatic",
      "speed":5,
      "pid": "204",
      "text": "Intercom, Chief Bridge Engineer: No, captain, sir. It is impossible, the brake thrusters are at the bottom of the meteor head. We cannot access them for repairs.\n\n[[Auto->Elohim Dialogue XI]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XI]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XI",
          "pid": "205",
          "selection": "1"
        }
      ],
      "cleanText": "Intercom, Chief Bridge Engineer: No, captain, sir. It is impossible, the brake thrusters are at the bottom of the meteor head. We cannot access them for repairs."
    },
    {
      "name": "Elohim Dialogue XI",
      "tags": "automatic",
      "speed":4,
      "pid": "205",
      "text": "Captain Macrose: ... Oh God...  Are we just going to let us crash into Earth? \n\n[[Auto->Elohim Dialogue XII]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XII]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XII",
          "pid": "206",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: ... Oh God...  Are we just going to let us crash into Earth?"
    },
    {
      "name": "Elohim Dialogue XII",
      "tags": "automatic",
      "speed":3,
      "pid": "206",
      "text": "Celean: ...Captain. I have a suggestion.\n\n[[Auto->Elohim Dialogue XIII]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XIII]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XIII",
          "pid": "207",
          "selection": "1"
        }
      ],
      "cleanText": "Celean: ...Captain. I have a suggestion."
    },
    {
      "name": "Elohim Dialogue XIII",
      "tags": "automatic",
      "speed":3,
      "pid": "207",
      "text": "Captain Macrose: ... Speak, Celean... Let us hear it\n\n[[Auto->Elohim Dialogue XIV]].",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XIV]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XIV",
          "pid": "208",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: ... Speak, Celean... Let us hear it\n\n."
    },
    {
      "name": "Elohim Dialogue XIV",
      "tags": "automatic",
	    "speed":6,
      "pid": "208",
      "text": "Celean: At the top of the meteor back lies the emergency eject. If pressed, it will cause the Elohim to eject from the meteor and the meteor will self-destruct... I will press it. We're the only ones with the authority to do so, and... they need you captain.\n\n[[Auto->Elohim Dialogue XV]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XV]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XV",
          "pid": "209",
          "selection": "1"
        }
      ],
      "cleanText": "Celean: At the top of the meteor back lies the emergency eject. If pressed, it will cause the Elohim to eject from the meteor and the meteor will self-destruct... I will press it. We're the only ones with the authority to do so, and... they need you captain."
    },
    {
      "name": "Elohim Dialogue XV",
      "tags": "automatic",
	    "speed":4,
      "pid": "209",
      "text": "Captain Macrose: Celean?.. What are you implying? You... Are you... sure?\n\n[[Auto->Elohim Dialogue XVI]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XVI]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XVI",
          "pid": "210",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: Celean?.. What are you implying? You... Are you... sure?"
    },
    {
      "name": "Elohim Dialogue XVI",
	    "speed":4,
      "tags": "automatic",
      "pid": "210",
      "text": "Celean: Yes... captain. I can do it... I will do it.\n\n[[Auto->Elohim Dialogue XVII]]",
      "links": [
        {
          "original": "[[Auto->Elohim Dialogue XVII]]",
          "label": "Auto",
          "newPassage": "Elohim Dialogue XVII",
          "pid": "211",
          "selection": "1"
        }
      ],
      "cleanText": "Celean: Yes... captain. I can do it... I will do it."
    },
    {
      "name": "Elohim Dialogue XVII",
      "tags": "automatic",
      "speed":8,
      "pid": "211",
      "text": "Captain Macrose: Alright. Make sure you bring your identification card... Good luck...and Celean?.. Thank you for your service.\n\n[[Auto->2nd Intro II]]",
      "links": [
        {
          "original": "[[Auto->2nd Intro II]]",
          "label": "Auto",
          "newPassage": "2nd Intro II",
          "pid": "212",
          "selection": "1"
        }
      ],
      "cleanText": "Captain Macrose: Alright. Make sure you bring your identification card... Good luck...and Celean?.. Thank you for your service."
    },
    {
      "name": "2nd Intro II",
	  "clearInv":"1",
      "tags": "notext",
      "pid": "212",
      "text": "Now, you are following the secretary of the Elohim, Celean. Her goal is to reach the emergency eject button at the edge of the meteor the Elohim is positioned on. First, she must get her identification card located in her barracks.\n\n[[Continue->Elohim Upper Bridge]]",
      "links": [
        {
          "original": "[[Continue->Elohim Upper Bridge]]",
          "label": "Continue",
          "newPassage": "Elohim Upper Bridge",
          "pid": "85",
          "selection": "1"
        }
      ],
      "cleanText": "Now, you are following the secretary of the Elohim, Celean. Her goal is to reach the emergency eject button at the edge of the meteor the Elohim is positioned on. First, she must get her identification card located in her barracks."
    },
    {
      "name": "West Pillar Lore",
      "tags": "notext",
      "pid": "213",
      "text": "You step foot into the Great Pillar. The engraved sign says \"The Great Pillar: This is the great pillar of Yalideem people. Ths pillar's purpose is to keep the meteor from rotating while it is propelled forward. It was built to be a symbol of the people and is one of the greatest constructions by the people.\"\n\n[[Continue->Western Great Pillar Gate]]",
      "links": [
        {
          "original": "[[Continue->Western Great Pillar Gate]]",
          "label": "Continue",
          "newPassage": "Western Great Pillar Gate",
          "pid": "117",
          "selection": "1"
        }
      ],
      "cleanText": "You step foot into the Great Pillar. The engraved sign says \"The Great Pillar: This is the great pillar of Yalideem people. Ths pillar's purpose is to keep the meteor from rotating while it is propelled forward. It was built to be a symbol of the people and is one of the greatest constructions by the people.\""
    },
    {
      "name": "North Pillar Lore",
      "tags": "notext",
      "pid": "214",
      "text": "You step foot into the Great Pillar. The engraved sign says \"The Meteor: When the destruction of the Yalideem's planet was upon them, they scanned for a new home planet. Afterwards, they found a meteor suitable for travel that was headed straight towards their target. They sent the remaining humans in a ship that lived on the meteor for years while the Elohim and the Great Pillar were constructed on it. They turned the meteor itself into a giant spaceship that can only travel along its destined path. The Yalideem people then went into cryogenic sleep aboard the Elohim while they waited for it to reach its destination.\"\n\n[[Continue->Northern Great Pillar Gate]]",
      "links": [
        {
          "original": "[[Continue->Northern Great Pillar Gate]]",
          "label": "Continue",
          "newPassage": "Northern Great Pillar Gate",
          "pid": "128",
          "selection": "1"
        }
      ],
      "cleanText": "You step foot into the Great Pillar. The engraved sign says \"The Meteor: When the destruction of the Yalideem's planet was upon them, they scanned for a new home planet. Afterwards, they found a meteor suitable for travel that was headed straight towards their target. They sent the remaining humans in a ship that lived on the meteor for years while the Elohim and the Great Pillar were constructed on it. They turned the meteor itself into a giant spaceship that can only travel along its destined path. The Yalideem people then went into cryogenic sleep aboard the Elohim while they waited for it to reach its destination.\""
    },
    {
      "name": "South Pillar Lore",
      "tags": "notext",
      "pid": "215",
      "text": "You step foot into the Great Pillar. The engraved sign says \"The Planet Ganeden: A people created with a largely religious backbone. They lived for ten thousand years aboard their home planet, Ganeden. They prospered and grew into a unified force across the planet. However, Ganeden was destroyed by an unknown force called the Ilioneaucs, which forced the Yalideem people to flee before the destruction of their planet.\"\n\n[[Continue->Southern Great Pillar Gate]]",
      "links": [
        {
          "original": "[[Continue->Southern Great Pillar Gate]]",
          "label": "Continue",
          "newPassage": "Southern Great Pillar Gate",
          "pid": "142",
          "selection": "1"
        }
      ],
      "cleanText": "You step foot into the Great Pillar. The engraved sign says \"The Planet Ganeden: A people created with a largely religious backbone. They lived for ten thousand years aboard their home planet, Ganeden. They prospered and grew into a unified force across the planet. However, Ganeden was destroyed by an unknown force called the Ilioneaucs, which forced the Yalideem people to flee before the destruction of their planet.\""
    },
    {
      "name": "East Pillar Lore",
      "tags": "notext",
      "pid": "216",
      "text": "You step foot into the Great Pillar. The engraved sign says \"The Ilioneaucs: An unknown force that caused the destruction of Ganeden. There are no records of what caused it, or perhaps it was sent by God as a punishment. The Ilioneaucs is seemingly unconnected disasterous occurrences one after another. These events include an illness that turned people into a puddle within hours of symptoms appearing, asteroids raining fire exclusively over populated areas, and finally the shrinking of the planet until it was observed to have formed a black hole. Oddly enough, the events of the Ilioneaucs were centered entirely around Ganeden and did not seem to ever spread beyond it. It was a disaster sudden and unimaginable.\"\n\n[[Continue->Eastern Great Pillar Gate]]",
      "links": [
        {
          "original": "[[Continue->Eastern Great Pillar Gate]]",
          "label": "Continue",
          "newPassage": "Eastern Great Pillar Gate",
          "pid": "146",
          "selection": "1"
        }
      ],
      "cleanText": "You step foot into the Great Pillar. The engraved sign says \"The Ilioneaucs: An unknown force that caused the destruction of Ganeden. There are no records of what caused it, or perhaps it was sent by God as a punishment. The Ilioneaucs is seemingly unconnected disasterous occurrences one after another. These events include an illness that turned people into a puddle within hours of symptoms appearing, asteroids raining fire exclusively over populated areas, and finally the shrinking of the planet until it was observed to have formed a black hole. Oddly enough, the events of the Ilioneaucs were centered entirely around Ganeden and did not seem to ever spread beyond it. It was a disaster sudden and unimaginable.\""
    },
    {
      "name": "Emergency Elevator F2",
      "tags": "automatic",
	    "speed":3,
      "pid": "217",
      "text": "You take the elevator down. Floor 2.\n\n[[Auto->Emergency Elevator F3]]",
      "links": [
        {
          "original": "[[Auto->Emergency Elevator F3]]",
          "label": "Auto",
          "newPassage": "Emergency Elevator F3",
          "pid": "218",
          "selection": "1"
        }
      ],
      "cleanText": "You take the elevator down. Floor 2."
    },
    {
      "name": "Emergency Elevator F3",
	    "speed":3,
      "tags": "automatic",
      "pid": "218",
      "text": "Floor 3. The elevator is slow.\n\n[[Auto->Emergency Elevator F4]]",
      "links": [
        {
          "original": "[[Auto->Emergency Elevator F4]]",
          "label": "Auto",
          "newPassage": "Emergency Elevator F4",
          "pid": "219",
          "selection": "1"
        }
      ],
      "cleanText": "Floor 3. The elevator is slow."
    },
    {
      "name": "Emergency Elevator F4",
	    "speed":3,
      "tags": "automatic",
      "pid": "219",
      "text": "Floor 4. The suspense is killing you.\n\n[[Auto->Emergency Elevator F5A]]",
      "links": [
        {
          "original": "[[Auto->Emergency Elevator F5A]]",
          "label": "Auto",
          "newPassage": "Emergency Elevator F5A",
          "pid": "220",
          "selection": "1"
        }
      ],
      "cleanText": "Floor 4. The suspense is killing you."
    },
    {
      "name": "Emergency Elevator F5A",
	    "speed":3,
      "tags": "automatic",
      "pid": "220",
      "text": "Floor 5. Ba-bing. The door opens slowly. You walk out.\n\n[[Auto->Emergency Elevator F5B]]",
      "links": [
        {
          "original": "[[Auto->Emergency Elevator F5B]]",
          "label": "Auto",
          "newPassage": "Emergency Elevator F5B",
          "pid": "150",
          "selection": "1"
        }
      ],
      "cleanText": "Floor 5. Ba-bing. The door opens slowly. You walk out."
    },
    {
      "name": "Emergency Button II",
	    "speed":1,
      "tags": "automatic",
      "pid": "221",
      "text": "...\n\n[[Auto->Emergency Button III]]",
      "links": [
        {
          "original": "[[Auto->Emergency Button III]]",
          "label": "Auto",
          "newPassage": "Emergency Button III",
          "pid": "222",
          "selection": "1"
        }
      ],
      "cleanText": "..."
    },
    {
      "name": "Emergency Button III",
      "tags": "notext",
      "pid": "222",
      "text": "Nothing happens. You keep scanning the card. It doesn't read it.\n\n[[Smash the glass->Emergency Button IV]]",
      "links": [
        {
          "original": "[[Smash the glass->Emergency Button IV]]",
          "label": "Smash the glass",
          "newPassage": "Emergency Button IV",
          "pid": "223",
          "selection": "1"
        }
      ],
      "cleanText": "Nothing happens. You keep scanning the card. It doesn't read it."
    },
    {
      "name": "Emergency Button IV",
      "tags": "notext",
      "pid": "223",
      "text": "Out of desperation, you smash the glass protecting the button.\n\n[[Press the Button->Emergency Button V]]",
      "links": [
        {
          "original": "[[Press the Button->Emergency Button V]]",
          "label": "Press the Button",
          "newPassage": "Emergency Button V",
          "pid": "224",
          "selection": "1"
        }
      ],
      "cleanText": "Out of desperation, you smash the glass protecting the button."
    },
    {
      "name": "Emergency Button V",
	    "speed":2,
      "tags": "automatic",
      "pid": "224",
      "text": "You press the button.\n\n[[Auto->Emergency Button VI]]",
      "links": [
        {
          "original": "[[Auto->Emergency Button VI]]",
          "label": "Auto",
          "newPassage": "Emergency Button VI",
          "pid": "225",
          "selection": "1"
        }
      ],
      "cleanText": "You press the button."
    },
    {
      "name": "Emergency Button VI",
      "tags": "automatic",
	    "speed": 1,
      "pid": "225",
      "text": "...\n\n[[Auto->Emergency Button VII]]",
      "links": [
        {
          "original": "[[Auto->Emergency Button VII]]",
          "label": "Auto",
          "newPassage": "Emergency Button VII",
          "pid": "226",
          "selection": "1"
        }
      ],
      "cleanText": "..."
    },
    {
      "name": "Emergency Button VII",
      "tags": "automatic",
      "speed":2,
      "pid": "226",
      "text": "Nothing happened.\n\n\n[[Auto->Part II Ending I]]",
      "links": [
        {
          "original": "[[Auto->Part II Ending I]]",
          "label": "Auto",
          "newPassage": "Part II Ending I",
          "pid": "227",
          "selection": "1"
        }
      ],
      "cleanText": "Nothing happened."
    },
    {
      "name": "Part II Ending I",
      "tags": "notext",
      "pid": "227",
      "text": "It was at this moment Celean realized the truth. They had been sabotaged. Someone, or something, did not want them to make it to Earth safely. There was no other explanation. She could try to warn the captain, but it would be too late.\n\n\nShe gave up.\n\n\n[[Continue->Part II Ending II]]",
      "links": [
        {
          "original": "[[Continue->Part II Ending II]]",
          "label": "Continue",
          "newPassage": "Part II Ending II",
          "pid": "228",
          "selection": "1"
        }
      ],
      "cleanText": "It was at this moment Celean realized the truth. They had been sabotaged. Someone, or something, did not want them to make it to Earth safely. There was no other explanation. She could try to warn the captain, but it would be too late.\n\n\nShe gave up."
    },
    {
      "name": "Part II Ending II",
      "tags": "notext",
      "pid": "228",
      "text": "The meteor could not and did not slow down. It crashed directly into the planet the Yalideem people called Earth. The impact instantly and tragically killed Celean, Captain Macrose, the staff aboard the Elohim, and every Yalideem sleeping within the Lifehold. The Elohim was obliterated, destroying all but a small amount of the data stored within the Library of Knowledge. The Yalideem people went extinct, and their legacy was almost entirely erased.\n\n\n[[Continue->Part II Ending III]]",
      "links": [
        {
          "original": "[[Continue->Part II Ending III]]",
          "label": "Continue",
          "newPassage": "Part II Ending III",
          "pid": "229",
          "selection": "1"
        }
      ],
      "cleanText": "The meteor could not and did not slow down. It crashed directly into the planet the Yalideem people called Earth. The impact instantly and tragically killed Celean, Captain Macrose, the staff aboard the Elohim, and every Yalideem sleeping within the Lifehold. The Elohim was obliterated, destroying all but a small amount of the data stored within the Library of Knowledge. The Yalideem people went extinct, and their legacy was almost entirely erased."
    },
    {
      "name": "Part II Ending III",
      "tags": "notext",
      "pid": "229",
      "text": "The people of Earth, simple hunters at the time, were culled from the impact of the meteor. Mesompa was among them. After the Earth cooled down, what is now known as the moon formed from the debris of meteor. The ancestors of the hunters, finally resurfaced and found the small amount of remaining data originally stored within the Library of Knowledge and began to thrive as people.  \n\n[[Continue->Part II Ending IV]]",
      "links": [
        {
          "original": "[[Continue->Part II Ending IV]]",
          "label": "Continue",
          "newPassage": "Part II Ending IV",
          "pid": "230",
          "selection": "1"
        }
      ],
      "cleanText": "The people of Earth, simple hunters at the time, were culled from the impact of the meteor. Mesompa was among them. After the Earth cooled down, what is now known as the moon formed from the debris of meteor. The ancestors of the hunters, finally resurfaced and found the small amount of remaining data originally stored within the Library of Knowledge and began to thrive as people."
    },
    {
      "name": "Part II Ending IV",
      "tags": "notext",
      "pid": "230",
      "text": "This is the very foundation of the civilization you now live in. However, it is an inconvenient truth, so it has been buried beneath lies. Or at least, that's the truth hidden within this tale.\n\n[[Continue->Part II Ending V]]",
      "links": [
        {
          "original": "[[Continue->Part II Ending V]]",
          "label": "Continue",
          "newPassage": "Part II Ending V",
          "pid": "231",
          "selection": "1"
        }
      ],
      "cleanText": "This is the very foundation of the civilization you now live in. However, it is an inconvenient truth, so it has been buried beneath lies. Or at least, that's the truth hidden within this tale."
    },
    {
      "name": "Part II Ending V",
      "tags": "notext",
      "pid": "231",
      "text": "Of course, though, that cannot be true. That is not what you, nor I, have been told throughout the ages. Well, in this instance you would be correct. This is no tale, it is a mere fable; as it isn't true. But fables are not the same as lies. Fables have a lesson.\n\nSo to you I say:\nWhat if it all was true?\n\n[[Ending->Ending]]",
      "links": [
        {
          "original": "[[Ending->Ending]]",
          "label": "Ending",
          "newPassage": "Ending",
          "pid": "232",
          "selection": "1"
        }
      ],
      "cleanText": "Of course, though, that cannot be true. That is not what you, nor I, have been told throughout the ages. Well, in this instance you would be correct. This is no tale, it is a mere fable; as it isn't true. But fables are not the same as lies. Fables have a lesson.\n\nSo to you I say:\nWhat if it all was true?"
    },
    {
      "name": "Ending",
      "tags": "notext",
      "pid": "232",
      "text": "__ _         \n / _(_)        \n| |_ _ _ __    \n|  _| | '_ \\   \n| | | | | | |_ \n|_| |_|_| |_(_)\n\nThank you for playing!",
      "links": [],
      "cleanText": "__ _         \n / _(_)        \n| |_ _ _ __    \n|  _| | '_ \\   \n| | | | | | |_ \n|_| |_|_| |_(_)\n\nThank you for playing! Type 'quit' to exit."
    }
  ]
}