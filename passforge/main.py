import datetime
import math
import re
import secrets
import string
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
BG = "#f5f5f7"
CARD_BG = "#ffffff"
BORDER = "#e2e2e6"
TEXT_PRIMARY = "#1d1d1f"
TEXT_SECONDARY = "#6e6e73"
ACCENT = "#0071e3"
ACCENT_DARK = "#0058b0"
SECOND_ACCENT = "#5e5ce6"
SECOND_ACCENT_DARK = "#4846b8"
FONT_FAMILY = "Helvetica"
UPPER_CHARS = string.ascii_uppercase
LOWER_CHARS = string.ascii_lowercase
DIGIT_CHARS = string.digits
MINUS_CHAR = "-"
UNDERLINE_CHAR = "_"
SPACE_CHAR = " "
SPECIAL_CHARS = "!\"#$%&'*+,./:;=?@^~"
BRACKET_CHARS = "[]{}()<>"
LATIN1_CHARS = "ÄäÖöÜüßµ¶§©®±"

SIMILAR_CHARS = "iI1lLo0O"

GUESSES_PER_SECOND = 100_000_000_000  # 100 billion/second
_BASE_PASSWORDS = [
    "password", "passwort", "senha", "contrasena",
    "qwerty", "qwertyuiop", "asdfghjkl", "zxcvbnm", "letmein", "trustno1",
    "iloveyou", "loveyou", "iloveu", "monkey", "dragon", "master", "shadow",
    "superman", "batman", "spiderman", "starwars", "pokemon", "minecraft",
    "fortnite", "roblox", "football", "baseball", "soccer", "hockey",
    "basketball", "sunshine", "princess", "freedom", "whatever", "trouble",
    "welcome", "hello", "admin", "administrator", "root", "toor", "login",
    "guest", "test", "demo", "sample", "temp", "changeme", "default",
    "user", "public", "secret", "private", "hunter", "ranger", "buster",
    "killer", "cookie", "chocolate", "flower", "butterfly", "angel",
    "peanut", "ginger", "tigger", "phoenix", "dolphin", "eagle", "falcon",
    "tiger", "lion", "panther", "wolf", "bear", "puppy", "kitten",
    "summer", "winter", "autumn", "spring", "forever", "always", "mylove",
    "sweetheart", "baby", "babygirl", "boyfriend", "girlfriend", "family",
    "friends", "bestfriend", "pro", "mother", "love",
    "computer", "internet", "network", "matrix", "ninja", "wizard",
    "warrior", "champion", "legend", "hero", "diamond", "gold", "silver",
    "money", "cash", "rich", "happy", "smile", "beautiful", "handsome",
    "sexy", "lovely", "cutie", "sweety", "honey", "sugar", "cupcake",
    "star", "moon", "sun", "sky", "ocean", "river", "mountain", "forest",
    "rainbow", "unicorn", "thunder", "lightning", "storm", "fire", "ice",
    "snow", "rain", "blessed", "faith", "hope", "peace", "destiny",
    "infinity", "genesis", "apollo", "zeus", "hercules", "titan",
    "olympus", "spartan", "gladiator", "samurai", "viking", "pirate",
    "cowboy", "sniper", "assassin", "soldier", "captain", "general",
    "rockstar", "superstar", "allstar", "immortal", "fearless", "outlaw",
    "rebel", "maverick", "myspace1", "blink182", "eminem",
    "friday", "monday", "purple", "orange", "yellow", "blackcat",
    "whitecat", "asdf1234", "abcdefg", "abcdefgh", "abcd1234", "a1b2c3",
    "1a2b3c4d", "1q2w3e4r", "q1w2e3r4", "1qaz2wsx", "qazwsx", "qazxsw",
    "qweasd", "zaq12wsx", "159753", "987654321", "159357", "147258369",
    "andreea", "andrei", "maria", "mariana", "elena", "ioana", "alexandra",
    "alexandru", "andrew", "andrea", "alex", "victoria", "victor", "laura",
    "paul", "paula", "george", "georgia", "daniel", "daniela", "stefan",
    "stefania", "stephanie", "stephen", "gabriel", "gabriela", "adrian",
    "adriana", "cristian", "cristina", "christian", "christina", "michael",
    "michelle", "jennifer", "jessica", "amanda", "ashley", "sarah", "john",
    "james", "robert", "david", "william", "richard", "joseph", "thomas",
    "charles", "christopher", "anthony", "mark", "steven", "kevin",
    "brian", "edward", "jason", "ryan", "jacob", "eric", "justin",
    "scott", "brandon", "benjamin", "samuel", "patrick", "jack", "julia",
    "juliana", "sofia", "sophia", "isabella", "emma", "olivia", "emily",
    "natalie", "nicole", "monica", "veronica", "valentina", "valentin",
    "vlad", "florin", "florian", "florina", "bianca", "diana", "raluca",
    "razvan", "bogdan", "catalin", "nicolae", "nicoleta", "constantin",
    "iulia", "iulian", "lucian", "luca", "matei", "matthew", "sebastian",
    "google", "facebook", "instagram", "snapchat", "whatsapp", "gmail",
    "yahoo", "hotmail", "outlook", "apple", "microsoft", "samsung",
    "playstation", "xbox", "nintendo", "steam", "twitter", "tiktok",
    "youtube", "netflix", "amazon", "spotify", "discord", "chelsea",
    "arsenal", "liverpool", "barcelona", "madrid", "juventus", "milan",
    "messi", "ronaldo", "mbappe", "neymar", "cristiano", "ferrari",
    "porsche", "mustang", "corvette", "harley", "yamaha",
    "sunflower", "daisy", "rose", "jasmine", "violet", "lavender",
    "cinnamon", "vanilla", "caramel", "strawberry", "blueberry", "coffee",
    "espresso", "latte", "mocha", "sunrise", "sunset", "twilight",
    "midnight", "horizon", "skyline", "galaxy", "universe", "cosmos",
    "saturn", "jupiter", "neptune", "comet", "meteor", "nebula",
    "opensesame", "abracadabra", "checkmate", "touchdown", "homerun",
    "victory", "winner", "topgun", "goodtimes", "swagger", "boss",
    "kingpin", "crown", "throne", "empire", "kingdom", "castle",
    "hacker", "coder", "gamer", "noob", "checkpoint", "firewall",
    "database", "server", "runescape", "warcraft", "diablo", "overwatch",
    "tetris", "solitaire",
    "ironman", "wolverine", "thor", "hulk", "avengers", "marvel",
    "harrypotter", "hogwarts", "gryffindor", "skywalker", "vader", "yoda",
    "jedi", "pikachu", "naruto", "goku",
    "teacher", "student", "doctor", "nurse", "lawyer", "engineer",
    "manager", "farmer", "police", "pilot", "driver", "singer", "dancer",
    "painter", "writer", "artist", "musician", "actor", "actress",
    "director", "producer", "author", "poet", "athlete", "player",
    "coach", "referee", "umpire", "scientist", "chef", "waiter",
    "cashier", "plumber", "electrician", "mechanic", "carpenter",
    "architect", "designer", "photographer", "journalist", "reporter",
    "editor", "publisher", "banker", "accountant", "analyst",
    "consultant", "therapist", "dentist", "surgeon", "pharmacist",
    "astronaut", "firefighter",
    "red", "blue", "green", "black", "white", "pink", "brown", "gray",
    "grey", "bronze", "crimson", "scarlet", "indigo", "magenta",
    "turquoise", "emerald", "sapphire", "ruby", "pearl", "amber", "jade",
    "coral", "ivory", "charcoal", "maroon", "navy", "teal", "olive",
    "beige",
    "tuesday", "wednesday", "thursday", "saturday", "sunday", "january",
    "february", "march", "april", "june", "july", "august", "september",
    "october", "november", "december",
    "smith", "johnson", "williams", "brown", "jones", "garcia", "miller",
    "davis", "rodriguez", "martinez", "hernandez", "lopez", "gonzalez",
    "wilson", "anderson", "thomas", "taylor", "moore", "jackson",
    "martin", "perez", "thompson", "white", "harris", "sanchez", "clark",
    "ramirez", "lewis", "robinson", "walker", "young", "allen", "king",
    "wright", "scott", "torres", "nguyen", "hill", "flores", "green",
    "adams", "nelson", "baker", "hall", "rivera", "campbell", "mitchell",
    "carter", "roberts", "phillips", "evans", "turner", "parker",
    "collins", "edwards", "stewart", "morris", "murphy", "cook",
    "rogers", "morgan", "peterson", "cooper", "reed", "bailey", "bell",
    "james", "watson", "brooks", "kelly", "sanders", "price", "bennett",
    "wood", "barnes", "ross", "henderson", "coleman", "jenkins", "perry",
    "powell", "long", "patterson", "hughes", "washington", "butler",
    "simmons", "foster", "bryant", "alexander", "russell", "griffin",
    "diaz", "hayes",
    "elephant", "giraffe", "zebra", "gorilla", "rhino", "hippo",
    "cheetah", "leopard", "jaguar", "cobra", "shark", "whale", "octopus",
    "penguin", "koala", "kangaroo", "panda", "raccoon", "squirrel",
    "rabbit", "hamster", "turtle", "lizard", "frog", "owl", "hawk",
    "sparrow", "robin", "swan", "duck", "goose", "chicken", "rooster",
    "cow", "horse", "sheep", "goat", "donkey", "mouse", "rat", "bat",
    "spider", "scorpion", "wasp", "beetle", "husky", "poodle", "bulldog",
    "labrador", "beagle", "chihuahua", "siamese", "persian", "tabby",
    "amazing", "awesome", "brilliant", "fantastic", "gorgeous",
    "incredible", "magnificent", "spectacular", "wonderful", "perfect",
    "special", "unique", "creative", "clever", "smart", "brave",
    "strong", "powerful", "mighty", "epic", "legendary", "classic",
    "vintage", "modern", "future", "ancient", "mystic", "magical",
    "enchanted", "charmed", "lucky", "fortune", "fate", "karma",
    "pizza", "burger", "sandwich", "pasta", "noodles", "sushi", "taco",
    "burrito", "cheese", "bacon", "sausage", "steak", "salad", "soup",
    "bread", "butter", "cream", "banana", "grape", "mango", "peach",
    "cherry", "melon", "lemon", "lime", "kiwi", "pineapple", "avocado",
    "tomato", "potato", "carrot", "onion", "garlic", "beer", "wine",
    "whiskey", "vodka", "tequila", "champagne", "cocktail", "juice",
    "soda", "donut", "pancake", "waffle", "muffin", "brownie", "pretzel",
    "popcorn", "candy", "lollipop", "marshmallow",
    "heart", "brain", "hand", "finger", "spirit", "soul", "mind",
    "trophy", "medal", "tournament", "league", "playoff", "rookie",
    "veteran", "stadium", "arena", "marathon", "sprint", "triathlon",
    "download", "upload", "wireless", "bluetooth", "software",
    "hardware", "keyboard", "monitor", "printer", "scanner", "router",
    "modem", "browser", "website", "webpage", "username", "userid",
    "logon", "logoff", "signin", "signup", "backup", "restore",
    "update", "upgrade", "install", "reboot", "restart", "gigabyte",
    "megabyte", "terabyte", "broadband", "ethernet", "antivirus",
    "malware", "spyware", "ransomware", "phishing", "encryption",
    "algorithm", "blockchain", "bitcoin", "crypto", "ethereum",
    "litecoin", "dogecoin",
    "1234567", "12344321", "1111111", "7654321", "1212121", "212121",
    "232323", "343434", "454545", "565656", "676767", "787878",
    "898989", "909090", "abcabc", "xyzxyz", "aaa111", "111aaa",
    "test1234", "temp1234", "demo1234", "guest1234", "user1234",
    "admin1234", "root1234", "newpass", "newpassword", "oldpassword",
    "mypassword", "yourpassword", "ourpassword", "thepassword",
    "hellothere", "generalkenobi", "opensource", "freeware", "shareware",
    "letsgo", "goodluck", "goodnight", "goodmorning", "goodbye",
    "seeyou", "missyou", "thankyou", "yolo", "lol",
    "office", "school", "college", "university", "kitchen", "bedroom",
    "bathroom", "garden", "house", "window", "apartment", "building",
    "village", "hometown", "paradise", "heaven", "utopia", "wonderland",
    "neverland", "fantasy", "adventure", "journey", "explorer",
    "traveler", "voyager", "pioneer", "frontier", "legacy", "triumph",
    "glory", "honor", "courage", "wisdom", "justice", "liberty",
    "harmony", "serenity", "tranquil", "peaceful", "blissful",
    "mary", "patricia", "linda", "barbara", "elizabeth", "susan", "margaret",
    "dorothy", "lisa", "nancy", "karen", "betty", "helen", "sandra", "donna",
    "carol", "ruth", "sharon", "kimberly", "deborah", "shirley", "cynthia",
    "angela", "melissa", "brenda", "amy", "anna", "rebecca", "virginia",
    "kathleen", "pamela", "martha", "debra", "stephanie", "carolyn", "christine",
    "marie", "janet", "catherine", "frances", "ann", "joyce", "celia", "teresa",
    "diane", "alice", "julie", "heather", "doris", "gloria", "evelyn", "jean",
    "cheryl", "mildred", "katherine", "joan", "judith", "rose", "janice",
    "kelly", "judy", "kathy", "theresa", "beverly", "denise", "tammy", "irene",
    "jane", "lori", "rachel", "marilyn", "kathryn", "louise", "sara", "anne",
    "jacqueline", "wanda", "bonnie", "ruby", "lois", "tina", "phyllis",
    "norma", "annie", "lillian", "robin", "peggy", "crystal", "gladys", "rita",
    "dawn", "connie", "florence", "tracy", "edna", "tiffany", "carmen", "rosa",
    "cindy", "grace", "wendy", "edith", "kim", "sherry", "sylvia", "josephine",
    "thelma", "shannon", "sheila", "ethel", "ellen", "elaine", "marjorie",
    "carrie", "charlotte", "esther", "pauline", "juanita", "anita", "rhonda",
    "hazel", "eva", "debbie", "leslie", "clara", "lucille", "jamie", "joanne",
    "eleanor", "valerie", "danielle", "megan", "alicia", "suzanne", "michele",
    "gail", "bertha", "darlene", "jill", "erin", "geraldine", "lauren",
    "cathy", "joann", "lorraine", "lynn", "sally", "regina", "erica",
    "beatrice", "dolores", "bernice", "audrey", "yvonne", "annette", "samantha",
    "marion", "dana", "stacy", "ana", "renee", "ida", "vivian", "roberta",
    "holly", "brittany", "melanie", "loretta", "yolanda", "jeanette", "laurie",
    "katie", "kristen", "vanessa", "alma", "sue", "elsie", "beth", "jeanne",
    "vicki", "carla", "tara", "rosemary", "eileen", "lucy", "stacey", "wilma",
    "gina", "kristin", "jessie", "agnes", "vera", "willie", "charlene", "bessie",
    "delores", "melinda", "arlene", "maureen", "colleen", "allison", "tamara",
    "joy", "constance", "lillie", "claudia", "jackie", "marcia", "tanya",
    "nellie", "minnie", "marlene", "heidi", "glenda", "lydia", "viola",
    "courtney", "marian", "stella", "caroline", "dora", "jo",
    "london", "paris", "newyork", "tokyo", "berlin", "rome", "sydney", "moscow",
    "beijing", "dubai", "chicago", "miami", "boston", "dallas", "austin",
    "seattle", "denver", "atlanta", "toronto", "vancouver", "montreal", "mexico",
    "brazil", "canada", "america", "europe", "asia", "africa", "portugal",
    "amsterdam", "vienna", "prague", "warsaw",
    "budapest", "athens", "lisbon", "stockholm", "oslo", "helsinki", "copenhagen",
    "dublin", "brussels", "geneva", "zurich", "munich", "frankfurt", "hamburg",
    "naples", "venice", "istanbul", "ankara", "seoul", "bangkok", "singapore",
    "manila", "jakarta", "kualalumpur", "mumbai", "delhi", "calcutta", "chennai",
    "karachi", "lahore", "dhaka", "cairo", "lagos", "nairobi", "capetown",
    "pretoria", "johannesburg", "buenosaires", "lima", "bogota", "caracas",
    "santiago", "saopaulo", "riodejaneiro",
    "avatar", "titanic", "inception", "xmen", "captainamerica", "blackwidow",
    "hawkeye", "thanos", "loki", "joker", "harleyquinn", "darthvader",
    "lukeskywalker", "chewbacca", "hansolo", "leia", "frodo", "gandalf",
    "aragorn", "legolas", "gimli", "sauron", "gollum", "dumbledore", "voldemort",
    "snape", "sirius", "hermione", "ronweasley", "draco", "malfoy", "jamesbond",
    "bourne", "indianajones", "jurassicpark", "terminator", "alien", "predator",
    "robocop", "rambo", "rocky", "godfather", "scarface", "goodfellas", "casino",
    "fargo", "pulpfiction", "killbill", "tarantino", "spielberg", "scorsese",
    "nolan", "kubrick", "hitchcock", "disney", "pixar", "mickey", "minnie",
    "donald", "daisy", "goofy", "simpsons", "homer", "marge", "bart", "maggie",
    "griffin", "peter", "stewie", "southpark", "cartman", "kyle", "stan",
    "kenny", "rick", "morty", "breakingbad", "walterwhite", "jessepinkman",
    "saulgoodman", "gameofthrones", "jonsnow", "daenerys", "targaryen", "stark",
    "lannister", "baratheon", "tyrell", "martell", "greyjoy", "walkingdead",
    "daryl", "michonne", "negan", "strangerthings", "eleven", "hopper",
    "dustin", "mike", "lucas", "hawkins", "startrek", "spock", "kirk", "picard",
    "enterprise", "tardis", "doctorwho", "dalek", "cyberman", "sherlock",
    "holmes", "moriarty", "poirot", "marple", "agathachristie", "stephenking",
    "tolkien", "rowling", "georgemartin",
    "audi", "bmw", "mercedes", "volkswagen", "toyota", "honda", "ford",
    "chevrolet", "nissan", "hyundai", "kia", "mazda", "subaru", "lexus", "jeep",
    "dodge", "tesla", "volvo", "fiat", "peugeot", "renault", "citroen", "dacia",
    "logan", "duster", "sandero", "stepway", "spring", "jogger", "lamborghini",
    "maserati", "astonmartin", "bentley", "rollsroyce", "jaguar", "landrover",
    "rangerover", "mclaren", "bugatti", "pagani", "koenigsegg", "suzuki",
    "kawasaki", "ducati", "harleydavidson", "triumph", "aprilia", "ktm",
    "husqvarna", "nike", "adidas", "puma", "reebok", "underarmour", "asics",
    "newbalance", "vans", "converse", "timberland", "gucci", "prada",
    "louisvuitton", "chanel", "dior", "hermes", "versace", "armani", "fendi",
    "balenciaga", "burberry", "rolex", "omega", "tagheuer", "breitling",
    "cartier", "patekphilippe", "audemarspiguet", "richardmille", "seiko",
    "casio", "gshock", "citizen", "tissot", "swatch", "lakers", "bulls",
    "celtics", "warriors", "heat", "knicks", "nets", "spurs", "mavericks",
    "rockets", "yankees", "redsox", "dodgers", "cubs", "giants", "cardinals",
    "mets", "braves", "phillies", "astros", "cowboys", "patriots", "packers",
    "steelers", "49ers", "eagles", "seahawks", "broncos", "raiders", "chiefs",
    "realmadrid", "bayernmunich", "manchesterunited", "manchestercity",
    "tottenham", "acmilan", "inter", "psg", "ajax", "porto", "benfica",
    "sporting",
    "pubg", "apex", "valorant", "csgo", "leagueoflegends", "dota", "wow",
    "starcraft", "zelda", "mario", "luigi", "bowser", "sonic", "pacman",
    "doom", "halo", "destiny", "skyrim", "fallout", "gta", "witcher",
    "cyberpunk", "persona", "finalfantasy", "charizard", "squirtle",
    "bulbasaur", "mewtwo", "eevee", "switch", "wii", "gamecube", "n64",
    "snes", "nes", "sega", "dreamcast", "atari", "arcade", "joystick",
    "gamepad", "controller", "headset", "display", "pixel", "resolution",
    "hd", "4k", "8k", "cpu", "gpu", "ram", "ssd", "hdd", "motherboard",
    "psu", "case", "fan", "cooler", "watercooling", "rgb", "led", "neon",
    "desktop", "pc", "mac", "macbook", "imac", "ipad", "iphone", "android",
    "smartphone", "smartwatch", "earbuds", "headphones", "speaker", "microphone",
    "webcam", "camera", "lens", "tripod", "flash", "battery", "charger",
    "cable", "usb", "hdmi", "displayport", "wifi", "hub", "cloud", "web",
    "site", "page", "link", "url", "domain", "host", "ip", "dns", "dhcp",
    "tcp", "udp", "http", "https", "ftp", "ssh", "telnet", "pop3", "imap", "smtp",
    "beatles", "queen", "nirvana", "metallica", "acdc", "pinkfloyd",
    "ledzeppelin", "rollingstones", "u2", "coldplay", "radiohead", "muse",
    "oasis", "blur", "rhem", "tupac", "snoopdogg", "drdre", "jayz",
    "beyonce", "rihanna", "drake", "kanye", "taylorswift", "ladygaga",
    "katyperry", "justinbieber", "edsheeran", "adele", "guitar", "piano",
    "drums", "bass", "violin", "cello", "flute", "trumpet", "saxophone",
    "shirt", "pants", "shoes", "socks", "hat", "coat", "jacket", "dress",
    "skirt", "glove", "scarf", "ring", "watch", "glasses", "desk", "chair",
    "table", "bed", "sofa", "couch", "lamp", "door", "wall", "floor", "roof",
    "room", "hammer", "wrench", "drill", "saw", "nail", "screw", "wood",
    "metal", "plastic", "glass", "paper", "pen", "pencil", "eraser", "ruler",
    "scissors", "tape", "glue", "book", "notebook", "folder", "bag",
    "backpack", "purse", "wallet", "key", "lock", "chain", "rope", "string",
    "wire", "cord", "plug", "socket", "light", "dark", "day", "night",
    "morning", "evening", "afternoon", "noon", "dawn", "dusk", "planet",
    "earth", "mars", "venus", "space", "time", "past", "present", "today",
    "tomorrow", "yesterday", "week", "month", "year", "decade", "century",
    "millennium", "season", "weather", "tree", "grass", "leaf", "branch",
    "root", "jungle", "desert", "sand", "dirt", "rock", "stone", "hill",
    "valley", "lake", "sea", "wave", "beach", "coast", "island",
    "fast", "slow", "quick", "speedy", "rapid", "hard", "soft", "rough",
    "smooth", "heavy", "light", "bright", "loud", "quiet", "silent", "noisy",
    "clean", "dirty", "clear", "blurred", "open", "closed", "empty", "full",
    "half", "whole", "part", "piece", "bit", "slice", "chunk", "block", "drop",
    "splash", "crash", "bang", "smash", "hit", "punch", "kick", "jump", "run",
    "walk", "crawl", "fly", "swim", "dive", "surf", "skate", "ski", "snowboard",
    "climb", "fall", "slip", "slide", "spin", "turn", "roll", "flip", "twist",
    "bend", "stretch", "pull", "push", "lift", "press", "squeeze", "crush",
    "break", "crack", "snap", "pop", "burst", "blow", "suck", "chew", "bite",
    "swallow", "eat", "drink", "taste", "smell", "hear", "listen", "see",
    "watch", "look", "stare", "blink", "wink",
    "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2000", "2001",
    "1999", "1998", "1997", "1996", "1995", "1990", "1980", "1970", "1985",
    "123123", "456456", "789789", "987987", "654654", "321321", "1q2w3e",
    "a1s2d3", "z1x2c3", "!@#$%^", "!@#$%", "12345!", "password!", "password123",
    "admin!", "letmein123", "qwerty12345", "asdfgh", "zxcvbn", "poiu", "lkjh",
    "mnbv", "qazwsxedc", "rfvujm", "tgbzhn", "yhnmju", "0987654321", "13579",
    "24680", "112233", "445566", "778899", "001122", "123321", "12344321",
    "1234554321", "123456654321", "abc123", "xyz123", "admin1", "admin123",
    "admin12345", "root123", "root12345", "user1", "user123", "user12345",
    "test1", "test123", "test12345", "guest1", "guest123", "guest12345",
    "demo1", "demo123", "demo12345", "pass123", "pass1234", "pass12345",
    "pass1", "pass2", "pass3", "secret123", "secret12345", "hello123",
    "hello12345", "welcome123", "welcome12345", "login123", "login12345",
    "master123", "master12345", "super123", "super12345", "ninja123",
    "ninja12345", "dragon123", "dragon12345", "monkey123", "monkey12345",
    "shadow123", "shadow12345", "hunter123", "hunter12345", "killer123",
    "killer12345", "iloveyou123", "loveyou123", "baby123", "baby12345",
    "sweet123", "sweet12345", "princess123", "princess12345", "angel123",
    "angel12345", "qaz", "wsx", "edc", "rfv", "tgb", "yhn", "ujm", "ikl",
    "zaq", "xsw", "cde", "vfr", "bgt", "nhy", "mju", "123qwe", "qwe123",
    "asd123", "123asd", "zxc123", "123zxc", "123456a", "a123456", "111222",
    "333444", "555666", "777888", "999000", "0000", "1111", "2222", "3333",
    "4444", "5555", "6666", "7777", "8888", "9999", "102030", "1230", "12345678",
    "andrei123", "andrei1234", "andrei2023", "andrei2024", "alex123", "alex1234", "alex2023", "alex2024",
    "maria123", "maria1234", "maria2023", "maria2024", "ionut123", "ionut1234", "ionut2023", "ionut2024",
    "mihai123", "mihai1234", "mihai2023", "mihai2024", "florin123", "florin1234", "florin2023", "florin2024",
    "stefan123", "stefan1234", "stefan2023", "stefan2024", "george123", "george1234", "george2023", "george2024",
    "ioana123", "ioana1234", "ioana2023", "ioana2024", "andreea123", "andreea1234", "andreea2023", "andreea2024",
    "cristi123", "cristi1234", "cristi2023", "cristi2024", "bogdan123", "bogdan1234", "bogdan2023", "bogdan2024",
    "catalin123", "catalin1234", "catalin2023", "catalin2024", "radu123", "radu1234", "radu2023", "radu2024",
    "gabriel123", "gabriel1234", "gabriel2023", "gabriel2024", "dan123", "dan1234", "dan2023", "dan2024",
    "john123", "john1234", "john2023", "john2024", "david123", "david1234", "david2023", "david2024",
    "michael123", "michael1234", "michael2023", "michael2024", "chris123", "chris1234", "chris2023", "chris2024",
    "mike123", "mike1234", "mike2023", "mike2024", "sarah123", "sarah1234", "sarah2023", "sarah2024",
    "jessica123", "jessica1234", "jessica2023", "jessica2024", "emily123", "emily1234", "emily2023", "emily2024",
    "spring2023", "spring2024", "spring2025", "spring123", "spring1234", "springtime", "springbreak",
    "summer2023", "summer2024", "summer2025", "summer123", "summer1234", "summertime", "summerlove",
    "autumn2023", "autumn2024", "autumn2025", "autumn123", "autumn1234", "fall2023", "fall2024", "fall2025",
    "winter2023", "winter2024", "winter2025", "winter123", "winter1234", "wintertime", "winterwonderland",
    "january2023", "january2024", "january123", "february2023", "february2024", "february123",
    "march2023", "march2024", "march123", "april2023", "april2024", "april123",
    "may2023", "may2024", "may123", "june2023", "june2024", "june123",
    "july2023", "july2024", "july123", "august2023", "august2024", "august123",
    "september2023", "september2024", "september123", "october2023", "october2024", "october123",
    "november2023", "november2024", "november123", "december2023", "december2024", "december123",
    "adminadmin", "sysadmin", "administrator1", "superuser", "supervisor", "rootroot", "toortoor",
    "ubnt", "ubiquiti", "mikrotik", "cisco", "cisco123", "cisco1234", "oracle", "oracle123", "postgres",
    "mysql", "sql", "sa", "system", "manager", "support", "service", "operator", "developer", "engineer",
    "pi", "raspberry", "raspberrypi", "alpine", "centos", "ubuntu", "debian", "kali", "fedora", "linux",
    "windows", "windows123", "apple123", "macbook123", "huawei", "zte", "tp-link", "d-link", "netgear",
    "linksys", "asus", "belkin", "zyxel", "epson", "brother", "canon", "hp", "lexmark", "xerox",
    "camera", "ipcam", "webcam", "video", "admin123456", "12345admin", "passwordadmin", "adminpassword",
    "aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
    "aquarius", "pisces", "aries123", "taurus123", "gemini123", "cancer123", "leo123", "virgo123",
    "libra123", "scorpio123", "sagittarius123", "capricorn123", "aquarius123", "pisces123",
    "zodiac", "astrology", "horoscope", "sun", "moon", "stars", "planet", "galaxy", "milkyway", "universe",
    "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "asteroid",
    "cocacola", "pepsi", "sprite", "fanta", "7up", "redbull", "monster", "gatorade", "starbucks",
    "mcdonalds", "kfc", "burgerking", "subway", "dominos", "pizzahut", "tacobell", "wendys",
    "nestle", "cadbury", "hershey", "mars", "snickers", "twix", "kitkat", "oreo", "milka",
    "walmart", "target", "costco", "ikea", "tesco", "carrefour", "auchan", "kaufland", "lidl", "aldi",
    "zara", "hm", "mango", "bershka", "pullandbear", "stradivarius", "levis", "diesel", "guess",
    "loreal", "nivea", "dove", "pantene", "gillette", "colgate", "crest", "oralb", "sensodyne",
    "crazy", "stupid", "idiot", "dumb", "loser", "lazy", "boring", "tired", "angry", "mad",
    "badboy", "badgirl", "playboy", "playgirl", "sexyboy", "sexygirl", "hotboy", "hotgirl",
    "fuckyou", "fucky0u", "bullshit", "crap", "damn", "damnit", "bitch", "bastard", "asshole",
    "sucks", "thissucks", "ihateyou", "ihatework", "ihateschool", "ihatemylife", "leavemealone",
    "whatever123", "idontcare", "idontknow", "nobody", "someone", "anyone", "everyone", "nothing",
    "1qaz", "2wsx", "3edc", "4rfv", "5tgb", "6yhn", "7ujm", "8ikl", "9ol.", "0p;/",
    "1qaz2wsx3edc", "qazwsxedcrfv", "plmoknijb", "okmijnuhb", "wsxedcrfv", "tgbyhnujm",
    "zaq12wsxcde3", "mko0nji9bhu8", "qweasdczx", "123qweasdzxc", "zxcvbnm,./", "asdfghjkl;'",
    "qwertyuiop[]", "1234567890-=", "!@#$%^&*()", "!@#$%^&*()_+", "qazwsx123", "wsxedc123",
    "asdf123", "fdsa", "rewq", "trewq", "ytrewq", "vcxza", "gfdsa", "hgfdsa", "jhgfds",
    "poiuytrewq", "lkjhgfdsa", "mnbvcxz", "0987654321qaz", "1234567890qwerty", "1q2w3e4r5t",
    "music", "dance", "sing", "paint", "draw", "read", "write", "travel", "photography",
    "fitness", "gym", "workout", "muscle", "yoga", "pilates", "crossfit", "bodybuilding",
    "running", "swimming", "cycling", "hiking", "climbing", "camping", "fishing", "hunting",
    "football123", "soccer123", "tennis", "golf", "rugby", "cricket", "boxing", "wrestling",
    "mma", "ufc", "judo", "karate", "taekwondo", "kungfu", "jiujitsu", "surfing", "skating",
    "snowboarding", "skiing", "chess", "poker", "casino123", "blackjack", "roulette", "lottery",
    "money123", "cash123", "dollar", "euro", "pound", "franc", "yen", "rupee", "ruble", "peso",
    "bitcoin123", "crypto123", "ethereum123", "dogecoin123", "shiba", "solana", "cardano", "ripple",
    "wallet123", "invest", "trading", "stocks", "bonds", "forex", "wealth", "millionaire", "billionaire",
    "bank", "banking", "finance", "credit", "debit", "visa", "mastercard", "paypal", "revolut",
    "motdepasse", "wachtwoord", "haslo", "lozinka", "heslo", "jelszo", "salasana", "adgangskode",
    "passord", "losenord", "contrasenya", "parool", "slaptazodis", "parole",
    "20232023", "20242024", "20252025", "20262026", "20202020", "20212021", "20222022",
    "2023!", "2024!", "2025!", "2026!", "123456789", "9876543210", "0123456789",
    "10203040", "11223344", "22334455", "33445566", "44556677", "55667788", "66778899",
    "696969", "69696969", "131313", "141414", "151515", "161616", "171717", "181818", "191919",
    "0722222222", "0733333333", "0744444444", "0755555555", "0766666666", "0777777777",
    "0788888888", "0799999999", "0123456789", "0000000000", "1111111111", "9999999999",
    "losangeles", "sanfrancisco", "houston", "philadelphia", "phoenix", "portland", "milwaukee", "nashville",
    "memphis", "orlando", "tampa", "cleveland", "pittsburgh", "cincinnati", "kansascity", "stlouis",
    "minneapolis", "detroit", "baltimore", "charlotte", "raleigh", "columbus", "indianapolis", "sacramento",
    "sandiego", "lasvegas", "neworleans", "auckland", "wellington", "melbourne", "brisbane", "perth",
    "adelaide", "hongkong", "shanghai", "beirut", "doha", "riyadh", "amman", "casablanca",
    "cox", "ward", "richardson", "watts", "howard", "bryan", "myers", "ford",
    "hamilton", "graham", "sullivan", "wallace", "woods", "cole", "jordan", "owens",
    "reynolds", "fisher", "chapman", "gardner",
    "napoli", "lazio", "roma", "dortmund", "schalke", "sevilla", "valencia", "villarreal",
    "monaco", "lyon", "marseille", "celtic", "rangers", "everton", "westham", "fenerbahce",
    "blossom", "harvest", "meadowlark", "songbird", "nightfall", "daybreak", "sunbeam", "moonbeam",
    "starburst", "skyline", "cityscape", "landscape", "seascape", "waterfall", "riverside", "lakeside",
    "hillside", "countryside", "backyard", "frontyard", "driveway", "hallway", "doorway", "stairway",
    "fireplace", "chimney", "veranda", "porch", "patio", "gazebo", "treehouse", "clubhouse",
    "farmhouse", "lighthouse", "warehouse", "greenhouse", "penthouse", "cottage", "cabin", "bungalow",
    "roadtrip", "getaway", "staycation", "holiday", "weekend", "campground", "trailhead", "basecamp",
    "outdoors", "wildlife", "ecosystem", "rainforest", "wetland", "grassland", "savanna", "highlands",
    "keepsake", "souvenir", "memento", "trinket", "heirloom", "relic", "artisan", "craftsman",
    "streaming", "podcast", "influencer", "hashtag", "trending", "unboxing", "livestream", "selfie",
    "vlogger", "youtuber", "esports", "cosplay", "fandom", "meme", "emoji", "gif",
    "sticker", "template", "widget", "plugin", "addon", "toolbar", "bookmark", "shortcut",
    "aurora", "solstice", "equinox", "constellation", "meteorite", "supernova", "quasar", "pulsar",
    "blackhole", "wormhole", "spacecraft"
]
_COMMON_SUFFIXES = [
    "", "1", "12", "123", "1234", "12345", "01", "007", "69", "67", "88", "99",
    "00", "21", "22", "23", "24", "25", "!", "!1",
] + [str(year) for year in range(2000, 2027)]


def _build_password_dictionary():
    dictionary = set()
    for word in _BASE_PASSWORDS:
        for suffix in _COMMON_SUFFIXES:
            dictionary.add(word + suffix)
    return frozenset(dictionary)


COMMON_PASSWORDS_DICTIONARY = _build_password_dictionary()
_KEYBOARD_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890"]


def _build_keyboard_sequences(min_length=4, max_length=6):
    sequences = set()
    for row in _KEYBOARD_ROWS:
        reversed_row = row[::-1]
        for length in range(min_length, max_length + 1):
            for i in range(len(row) - length + 1):
                sequences.add(row[i:i + length])
                sequences.add(reversed_row[i:i + length])
    return frozenset(sequences)


KNOWN_KEYBOARD_SEQUENCES = _build_keyboard_sequences()


def contains_keyboard_pattern(password_lower, min_length=4):
    n = len(password_lower)
    max_len = min(6, n)
    for length in range(min_length, max_len + 1):
        for i in range(n - length + 1):
            if password_lower[i:i + length] in KNOWN_KEYBOARD_SEQUENCES:
                return True
    return False
_NAME_YEAR_PATTERN = re.compile(r"[A-Za-zĂÂÎȘȚăâîșțŞşŢţ]{3,}(\d{4})")


def contains_name_year_pattern(password):
    for match in _NAME_YEAR_PATTERN.finditer(password):
        year = int(match.group(1))
        if 1940 <= year <= 2035:
            return True
    return False
_MIN_EMBEDDED_WORD_LENGTH = 4
_BASE_WORDS_SET = frozenset(
    w for w in _BASE_PASSWORDS if len(w) >= _MIN_EMBEDDED_WORD_LENGTH
)
_BASE_WORD_LENGTHS = sorted({len(w) for w in _BASE_WORDS_SET})


def contains_dictionary_word(password_lower):
    n = len(password_lower)
    for length in _BASE_WORD_LENGTHS:
        if length > n:
            break
        for i in range(n - length + 1):
            if password_lower[i:i + length] in _BASE_WORDS_SET:
                return True
    return False
def contains_alphanumeric_sequence(password, min_length=4):
    n = len(password)
    if n < min_length:
        return False
    p = password.lower()
    ascending_len = 1
    descending_len = 1
    for i in range(1, n):
        prev, curr = p[i - 1], p[i]
        same_type = (prev.isalpha() and curr.isalpha()) or (prev.isdigit() and curr.isdigit())
        if same_type:
            diff = ord(curr) - ord(prev)
            ascending_len = ascending_len + 1 if diff == 1 else 1
            descending_len = descending_len + 1 if diff == -1 else 1
        else:
            ascending_len = 1
            descending_len = 1
        if ascending_len >= min_length or descending_len >= min_length:
            return True
    return False
_LEET_SUBSTITUTIONS = {
    "@": "a", "4": "a", "3": "e", "1": "i", "!": "i", "0": "o",
    "$": "s", "5": "s", "7": "t", "+": "t",
}


def normalize_leet(password_lower):
    return "".join(_LEET_SUBSTITUTIONS.get(c, c) for c in password_lower)


def contains_repeated_block(password_lower, min_block_length=2):
    n = len(password_lower)
    if n < min_block_length * 2:
        return False
    for block_len in range(min_block_length, n // 2 + 1):
        if n % block_len != 0:
            continue
        block = password_lower[:block_len]
        if block * (n // block_len) == password_lower:
            return True
    return False


def check_weak_patterns(password):
    if not password:
        return False, ""

    p_lower = password.lower()

    if p_lower in COMMON_PASSWORDS_DICTIONARY:
        return True, "Common / dictionary password!"

    if normalize_leet(p_lower) in COMMON_PASSWORDS_DICTIONARY:
        return True, "Leet variant of a common password!"

    if contains_dictionary_word(p_lower):
        return True, "Contains a common word!"

    if contains_keyboard_pattern(p_lower):
        return True, "Keyboard pattern!"

    if contains_name_year_pattern(password):
        return True, "Word + Year!"

    if contains_alphanumeric_sequence(password, min_length=4):
        return True, "Alphabetic/numeric sequence!"

    if contains_repeated_block(p_lower):
        return True, "Repeated character block!"

    return False, ""
_RAW_MEMORABLE_WORDS = [
    "Nougat", "Mercury", "Filter", "Pretzel", "Mosaic", "Canyon", "Compass", "Harbor",
    "Willow", "Granite", "Comet", "Thistle", "Anchor", "Beacon", "Cobalt", "Drizzle",
    "Fable", "Glacier", "Jasper", "Kernel", "Lagoon", "Meadow", "Nebula", "Oasis",
    "Pixel", "Quartz", "Ripple", "Summit", "Tundra", "Umbra", "Vortex", "Whisper",
    "Xenon", "Yonder", "Zephyr", "Basalt", "Cascade", "Fjord", "Grotto", "Haven",
    "Inlet", "Juniper", "Knoll", "Ledge", "Marsh", "Nectar", "Onyx", "Prairie",
    "Quill", "Reef", "Sable", "Terrace", "Utopia", "Vapor", "Wharf", "Yeti",
    "Zenith", "Biscuit", "Caramel", "Doughnut", "Espresso", "Fondue", "Granola", "Honeycomb",
    "Icing", "Jelly", "Kebab", "Licorice", "Marmalade", "Noodle", "Oatmeal", "Pancake",
    "Quinoa", "Ravioli", "Sorbet", "Tortilla", "Waffle", "Yogurt", "Zucchini", "Apricot",
    "Basil", "Cinnamon", "Drumstick", "Eclair", "Graphite", "Helium", "Iodine", "Krypton",
    "Limestone", "Magnesium", "Nickel", "Opal", "Platinum", "Radium", "Sulfur", "Titanium",
    "Wolfram", "Zircon", "Cinder", "Ferrite", "Vermilion", "Lantern", "Chisel", "Drawer",
    "Envelope", "Funnel", "Gadget", "Hinge", "Jigsaw", "Ladle", "Mirror", "Needle",
    "Origami", "Paddle", "Quiver", "Ribbon", "Bracket", "Satchel", "Trowel", "Umbrella",
    "Vessel", "Wrench", "Xylophone", "Yardstick", "Zipper", "Otter", "Heron", "Lynx",
    "Raven", "Beaver", "Gecko", "Ibis", "Jackal", "Lemur", "Mantis", "Newt",
    "Ocelot", "Puffin", "Quokka", "Toucan", "Urchin", "Yak", "Meerkat", "Narwhal",
    "Pangolin", "Salamander", "Wombat", "Estuary", "Foothill", "Geyser", "Highland", "Isthmus",
    "Moor", "Notch", "Overlook", "Plateau", "Ravine", "Steppe", "Thicket", "Cavern",
    "Dune", "Echo", "Riddle", "Puzzle", "Rhythm", "Saga", "Tempo", "Cipher",
    "Domino", "Enigma", "Fresco", "Glimmer", "Haiku", "Illusion", "Jubilee", "Labyrinth",
    "Melody", "Nostalgia", "Odyssey", "Paradox", "Quest", "Symphony", "Tapestry", "Velvet",
    "Albatross", "Alpaca", "Antelope", "Badger", "Bison", "Bobcat", "Buffalo", "Camel",
    "Canary", "Caribou", "Cassowary", "Caterpillar", "Chameleon", "Cheetah", "Chinchilla", "Chipmunk",
    "Cobra", "Cockatoo", "Condor", "Cougar", "Coyote", "Crocodile", "Dolphin", "Dragonfly",
    "Echidna", "Elephant", "Falcon", "Ferret", "Flamingo", "Gazelle", "Giraffe", "Gorilla",
    "Grasshopper", "Grizzly", "Hamster", "Hedgehog", "Hornet", "Iguana", "Impala", "Jaguar",
    "Kangaroo", "Koala", "Kookaburra", "Leopard", "Llama", "Lobster", "Macaw", "Mallard",
    "Mammoth", "Manatee", "Marmot", "Mongoose", "Moose", "Mustang", "Octopus", "Ostrich",
    "Panther", "Pelican", "Penguin", "Platypus", "Porcupine", "Possum", "Python", "Raccoon",
    "Reindeer", "Rhinoceros", "Scorpion", "Seahorse", "Seagull", "Skunk", "Sloth", "Snail",
    "Sparrow", "Squid", "Squirrel", "Stallion", "Starfish", "Stingray", "Stork", "Swallow",
    "Swan", "Tarantula", "Tiger", "Tortoise", "Turkey", "Vulture", "Walrus", "Weasel",
    "Wolverine", "Woodpecker", "Zebra", "Acorn", "Almond", "Apple", "Avocado", "Banana",
    "Barley", "Blackberry", "Blueberry", "Broccoli", "Cabbage", "Cantaloupe", "Carrot", "Cashew",
    "Cauliflower", "Celery", "Cherry", "Chestnut", "Coconut", "Cranberry", "Cucumber", "Eggplant",
    "Fig", "Garlic", "Grapefruit", "Hazelnut", "Lemon", "Lentil", "Lettuce", "Mango",
    "Melon", "Mushroom", "Mustard", "Nutmeg", "Olive", "Onion", "Orange", "Papaya",
    "Parsley", "Parsnip", "Peach", "Peanut", "Pear", "Pecan", "Pepper", "Pineapple",
    "Plum", "Pomegranate", "Potato", "Pumpkin", "Radish", "Raspberry", "Rhubarb", "Rosemary",
    "Saffron", "Sesame", "Spinach", "Squash", "Strawberry", "Sunflower", "Tangerine", "Tomato",
    "Turnip", "Vanilla", "Walnut", "Watermelon", "Wheat", "Arrow", "Axe", "Balloon",
    "Barrel", "Basket", "Battery", "Blanket", "Bottle", "Broom", "Brush", "Bucket",
    "Button", "Cabinet", "Camera", "Candle", "Canvas", "Carpet", "Chalice", "Clock",
    "Closet", "Coin", "Comb", "Cushion", "Cylinder", "Dagger", "Desk", "Engine",
    "Fabric", "Flute", "Fork", "Furnace", "Guitar", "Hammer", "Helmet", "Hook",
    "Kettle", "Knife", "Lamp", "Lasso", "Lens", "Magnet", "Mallet", "Mattress",
    "Microscope", "Motor", "Napkin", "Oven", "Palette", "Pencil", "Piano", "Pillow",
    "Pliers", "Pocket", "Potion", "Pulley", "Radar", "Radio", "Razor", "Rocket",
    "Rope", "Saddle", "Scalpel", "Scissors", "Shield", "Shovel", "Sieve", "Skateboard",
    "Skillet", "Sledge", "Snorkel", "Soap", "Socket", "Spatula", "Spear", "Sphere",
    "Spoon", "Spring", "Stamp", "Stapler", "Stethoscope", "Stove", "Syringe", "Table",
    "Telescope", "Tent", "Thermometer", "Thread", "Tractor", "Train", "Trampoline", "Tripod",
    "Tweezers", "Vacuum", "Valve", "Violin", "Wagon", "Wallet", "Wheel", "Whistle",
    "Window", "Wire", "Yoyo", "Zinc", "Asteroid", "Avalanche", "Blizzard", "Boulder",
    "Breeze", "Brook", "Cave", "Cliff", "Cloud", "Crater", "Creek", "Cyclone",
    "Dawn", "Desert", "Dew", "Dust", "Earthquake", "Eclipse", "Ember", "Equator",
    "Flint", "Flood", "Fog", "Forest", "Frost", "Galaxy", "Hail", "Horizon",
    "Hurricane", "Iceberg", "Island", "Jungle", "Lightning", "Meteor", "Monsoon", "Moon",
    "Mountain", "Ocean", "Orbit", "Planet", "Rain", "River", "Rock", "Snow",
    "Star", "Storm", "Stream", "Sun", "Sunset", "Thunder", "Tide", "Tornado",
    "Tsunami", "Twilight", "Volcano", "Wind",
    "Abandon", "Ability", "Able", "About", "Above", "Absent", "Absorb", "Abstract",
    "Absurd", "Abuse", "Access", "Accident", "Account", "Accuse", "Achieve", "Acid",
    "Acoustic", "Acquire", "Across", "Act", "Action", "Actor", "Actress", "Actual",
    "Adapt", "Add", "Addict", "Address", "Adjust", "Admit", "Adult", "Advance",
    "Advice", "Aerobic", "Affair", "Afford", "Afraid", "Again", "Age", "Agent",
    "Agree", "Ahead", "Aim", "Air", "Airport", "Aisle", "Alarm", "Album",
    "Alcohol", "Alert", "Alien", "All", "Alley", "Allow", "Almost", "Alone",
    "Alpha", "Already", "Also", "Alter", "Always", "Amateur", "Amazing", "Among",
    "Amount", "Amused", "Analyst", "Anchor", "Ancient", "Anger", "Angle", "Angry",
    "Animal", "Ankle", "Announce", "Annual", "Another", "Answer", "Antenna", "Antique",
    "Anxiety", "Any", "Apart", "Apology", "Appear", "Apple", "Approve", "April",
    "Arch", "Arctic", "Area", "Arena", "Argue", "Arm", "Armed", "Armor",
    "Army", "Around", "Arrange", "Arrest", "Arrive", "Arrow", "Art", "Artefact",
    "Artist", "Artwork", "Ask", "Aspect", "Assault", "Asset", "Assist", "Assume",
    "Asthma", "Athlete", "Atom", "Attack", "Attend", "Attitude", "Attract", "Auction",
    "Audit", "August", "Aunt", "Author", "Auto", "Autumn", "Average", "Avocado",
    "Avoid", "Awake", "Aware", "Away", "Awesome", "Awful", "Awkward", "Axis",
    "Baby", "Bachelor", "Bacon", "Badge", "Bag", "Balance", "Balcony", "Ball",
    "Bamboo", "Banana", "Banner", "Bar", "Barely", "Bargain", "Barrel", "Base",
    "Basic", "Basket", "Battle", "Beach", "Bean", "Beauty", "Because", "Become",
    "Beef", "Before", "Begin", "Behave", "Behind", "Believe", "Below", "Belt",
    "Bench", "Benefit", "Best", "Betray", "Better", "Between", "Beyond", "Bicycle",
    "Bid", "Bike", "Bind", "Biology", "Bird", "Birth", "Bitter", "Black",
    "Blade", "Blame", "Blanket", "Blast", "Bleak", "Bless", "Blind", "Blood",
    "Blossom", "Blouse", "Blue", "Blur", "Blush", "Board", "Boat", "Body",
    "Boil", "Bomb", "Bone", "Bonus", "Book", "Boost", "Border", "Boring",
    "Borrow", "Boss", "Bottom", "Bounce", "Box", "Boy", "Bracket", "Brain",
    "Brand", "Brass", "Brave", "Bread", "Breeze", "Brick", "Bridge", "Brief",
    "Bright", "Bring", "Brisk", "Broccoli", "Broken", "Bronze", "Broom", "Brother",
    "Brown", "Brush", "Bubble", "Buddy", "Budget", "Buffalo", "Build", "Bulb",
    "Bulk", "Bullet", "Bundle", "Bunker", "Burden", "Burger", "Burst", "Bus",
    "Business", "Busy", "Butter", "Buyer", "Buzz", "Cabbage", "Cabin", "Cable",
    "Cactus", "Cage", "Cake", "Call", "Calm", "Camera", "Camp", "Can",
    "Canal", "Cancel", "Candy", "Cannon", "Canoe", "Canvas", "Canyon", "Capable",
    "Capital", "Captain", "Car", "Carbon", "Card", "Cargo", "Carpet", "Carry",
    "Cart", "Case", "Cash", "Casino", "Castle", "Casual", "Cat", "Catalog",
    "Catch", "Category", "Cattle", "Caught", "Cause", "Caution", "Cave", "Ceiling",
    "Celery", "Cement", "Census", "Century", "Cereal", "Certain", "Chair", "Chalk",
    "Champion", "Change", "Chaos", "Chapter", "Charge", "Chase", "Chat", "Cheap",
    "Check", "Cheese", "Chef", "Cherry", "Chest", "Chicken", "Chief", "Child",
    "Chimney", "Choice", "Choose", "Chronic", "Chuckle", "Chunk", "Churn", "Cigar",
    "Cinnamon", "Circle", "Citizen", "City", "Civil", "Claim", "Clap", "Clarify",
    "Claw", "Clay", "Clean", "Clerk", "Clever", "Click", "Client", "Cliff",
    "Climb", "Clinic", "Clip", "Clock", "Clog", "Close", "Cloth", "Cloud",
    "Clown", "Club", "Clump", "Cluster", "Clutch", "Coach", "Coast", "Coconut",
    "Code", "Coffee", "Coil", "Coin", "Collect", "Color", "Column", "Combine",
    "Come", "Comfort", "Comic", "Common", "Company", "Concert", "Conduct", "Confirm",
    "Congress", "Connect", "Consider", "Control", "Convince", "Cook", "Cool", "Copper",
    "Copy", "Coral", "Core", "Corn", "Correct", "Cost", "Cotton", "Couch",
    "Country", "Couple", "Course", "Cousin", "Cover", "Coyote", "Crack", "Cradle",
    "Craft", "Cram", "Crane", "Crash", "Crater", "Crawl", "Crazy", "Cream",
    "Credit", "Creek", "Crew", "Cricket", "Crime", "Crisp", "Critic", "Crop",
    "Cross", "Crouch", "Crowd", "Crucial", "Cruel", "Cruise", "Crumble", "Crunch",
    "Crush", "Cry", "Crystal", "Cube", "Culture", "Cup", "Cupboard", "Curious",
    "Current", "Curtain", "Curve", "Cushion", "Custom", "Cute", "Cycle", "Dad",
    "Damage", "Damp", "Dance", "Danger", "Daring", "Dash", "Daughter", "Dawn",
    "Day", "Deal", "Debate", "Debris", "Decade", "December", "Decide", "Decline",
    "Decorate", "Decrease", "Deer", "Defense", "Define", "Defy", "Degree", "Delay",
    "Deliver", "Demand", "Demise", "Denial", "Dentist", "Deny", "Depart", "Depend",
    "Deposit", "Depth", "Deputy", "Derive", "Describe", "Desert", "Design", "Desk",
    "Despair", "Destroy", "Detail", "Detect", "Develop", "Device", "Devote", "Diagram",
    "Dial", "Diamond", "Diary", "Dice", "Diesel", "Diet", "Differ", "Digital",
    "Dignity", "Dilemma", "Dinner", "Dinosaur", "Direct", "Dirt", "Disagree", "Discover",
    "Disease", "Dish", "Dismiss", "Disorder", "Display", "Distance", "Divert", "Divide",
    "Divorce", "Dizzy", "Doctor", "Document", "Dog", "Doll", "Dolphin", "Domain",
    "Donate", "Donkey", "Donor", "Door", "Dose", "Double", "Dove", "Draft",
    "Dragon", "Drama", "Drastic", "Draw", "Dream", "Dress", "Drift", "Drill",
    "Drink", "Drip", "Drive", "Drop", "Drum", "Dry", "Duck", "Dumb",
    "Dune", "During", "Dust", "Dutch", "Duty", "Dwarf", "Dynamic", "Eager",
    "Eagle", "Early", "Earn", "Earth", "Easily", "East", "Easy", "Echo",
    "Ecology", "Economy", "Edge", "Edit", "Educate", "Effort", "Egg", "Eight",
    "Either", "Elbow", "Elder", "Electric", "Elegant", "Element", "Elephant", "Elevator",
    "Elite", "Else", "Embark", "Embody", "Embrace", "Emerge", "Emotion", "Employ",
    "Empower", "Empty", "Enable", "Enact", "End", "Endless", "Endorse", "Enemy",
    "Energy", "Enforce", "Engage", "Engine", "Enhance", "Enjoy", "Enlist", "Enough",
    "Enrich", "Enroll", "Ensure", "Enter", "Entire", "Entry", "Envelope", "Episode",
    "Equal", "Equip", "Era", "Erase", "Erode", "Erosion", "Error", "Erupt",
    "Escape", "Essay", "Essence", "Estate", "Eternal", "Ethics", "Evidence", "Evil",
    "Evoke", "Evolve", "Exact", "Example", "Excess", "Exchange", "Excite", "Exclude",
    "Excuse", "Execute", "Exercise", "Exhaust", "Exhibit", "Exile", "Exist", "Exit",
    "Exotic", "Expand", "Expect", "Expire", "Explain", "Expose", "Express", "Extend",
    "Extra", "Eye", "Eyebrow", "Fabric", "Face", "Faculty", "Fade", "Faint",
    "Faith", "Fall", "False", "Fame", "Family", "Famous", "Fan", "Fancy",
    "Fantasy", "Farm", "Fashion", "Fat", "Fatal", "Father", "Fatigue", "Fault",
    "Favorite", "Feature", "February", "Federal", "Fee", "Feed", "Feel", "Female",
    "Fence", "Festival", "Fetch", "Fever", "Few", "Fiber", "Fiction", "Field",
    "Figure", "File", "Film", "Filter", "Final", "Find", "Fine", "Finger",
    "Finish", "Fire", "Firm", "First", "Fiscal", "Fish", "Fit", "Fitness",
    "Fix", "Flag", "Flame", "Flash", "Flat", "Flavor", "Flee", "Flight",
    "Flip", "Float", "Flock", "Floor", "Flower", "Fluid", "Flush", "Fly",
    "Foam", "Focus", "Fog", "Foil", "Fold", "Follow", "Food", "Foot",
    "Force", "Forest", "Forget", "Fork", "Fortune", "Forum", "Forward", "Fossil",
    "Foster", "Found", "Fox", "Fragile", "Frame", "Frequent", "Fresh", "Friend",
    "Fringe", "Frog", "Front", "Frost", "Frown", "Frozen", "Fruit", "Fuel",
    "Fun", "Funny", "Furnace", "Fury", "Future", "Gadget", "Gain", "Galaxy",
    "Gallery", "Game", "Gap", "Garage", "Garbage", "Garden", "Garlic", "Garment",
    "Gas", "Gasp", "Gate", "Gather", "Gauge", "Gaze", "General", "Genius",
    "Genre", "Gentle", "Genuine", "Gesture", "Ghost", "Giant", "Gift", "Giggle",
    "Ginger", "Giraffe", "Girl", "Give", "Glad", "Glance", "Glare", "Glass",
    "Glide", "Glimpse", "Globe", "Gloom", "Glory", "Glove", "Glow", "Glue",
    "Goat", "Goddess", "Gold", "Good", "Goose", "Gorilla", "Gospel", "Gossip",
    "Govern", "Gown", "Grab", "Grace", "Grain", "Grant", "Grape", "Grass",
    "Gravity", "Great", "Green", "Grid", "Grief", "Grit", "Grocery", "Group",
    "Grow", "Grunt", "Guard", "Guess", "Guide", "Guilt", "Guitar", "Gun",
    "Gym", "Habit", "Hair", "Half", "Hammer", "Hamster", "Hand", "Happy",
    "Harbor", "Hard", "Harsh", "Harvest", "Hat", "Have", "Hawk", "Hazard",
    "Head", "Health", "Heart", "Heavy", "Hedgehog", "Height", "Hello", "Helmet",
    "Help", "Hen", "Hero", "Hidden", "High", "Hill", "Hint", "Hip",
    "Hire", "History", "Hobby", "Hockey", "Hold", "Hole", "Holiday", "Hollow",
    "Home", "Honey", "Hood", "Hope", "Horn", "Horror", "Horse", "Hospital",
    "Host", "Hotel", "Hour", "Hover", "Hub", "Huge", "Human", "Humble",
    "Humor", "Hundred", "Hungry", "Hunt", "Hurdle", "Hurry", "Hurt", "Husband",
    "Hybrid", "Ice", "Icon", "Idea", "Identify", "Idle", "Ignore", "Ill",
    "Illegal", "Illness", "Image", "Imitate", "Immense", "Immune", "Impact", "Impose",
    "Improve", "Impulse", "Inch", "Include", "Income", "Increase", "Index", "Indicate",
    "Indoor", "Industry", "Infant", "Inflict", "Inform", "Inhale", "Inherit", "Initial",
    "Inject", "Injury", "Inmate", "Inner", "Innocent", "Input", "Inquiry", "Insane",
    "Insect", "Inside", "Inspire", "Install", "Intact", "Interest", "Into", "Invest",
    "Invite", "Involve", "Iron", "Island", "Isolate", "Issue", "Item", "Ivory",
    "Jacket", "Jaguar", "Jar", "Jazz", "Jealous", "Jeans", "Jelly", "Jewel",
    "Job", "Join", "Joke", "Journey", "Joy", "Judge", "Juice", "Jump",
    "Jungle", "Junior", "Junk", "Just", "Kangaroo", "Keen", "Keep", "Ketchup",
    "Key", "Kick", "Kid", "Kidney", "Kind", "Kingdom", "Kiss", "Kit",
    "Kitchen", "Kite", "Kitten", "Kiwi", "Knee", "Knife", "Knock", "Know",
    "Lab", "Label", "Labor", "Ladder", "Lady", "Lake", "Lamp", "Language",
    "Laptop", "Large", "Later", "Latin", "Laugh", "Laundry", "Lava", "Law",
    "Lawn", "Lawsuit", "Layer", "Lazy", "Leader", "Leaf", "Learn", "Leave",
    "Lecture", "Left", "Leg", "Legal", "Legend", "Leisure", "Lemon", "Lend",
    "Length", "Lens", "Leopard", "Lesson", "Letter", "Level", "Liar", "Liberty",
    "Library", "License", "Life", "Lift", "Light", "Like", "Limb", "Limit",
    "Link", "Lion", "Liquid", "List", "Little", "Live", "Lizard", "Load",
    "Loan", "Lobster", "Local", "Lock", "Logic", "Lonely", "Long", "Loop",
    "Lottery", "Loud", "Lounge", "Love", "Loyal", "Lucky", "Luggage", "Lumber",
    "Lunar", "Lunch", "Luxury", "Lyrics", "Machine", "Mad", "Magic", "Magnet",
    "Maid", "Mail", "Main", "Major", "Make", "Mammal", "Man", "Manage",
    "Mandate", "Mango", "Mansion", "Manual", "Maple", "Marble", "March", "Margin",
    "Marine", "Market", "Marriage", "Mask", "Mass", "Master", "Match", "Material",
    "Math", "Matrix", "Matter", "Maximum", "Maze", "Meadow", "Mean", "Measure",
    "Meat", "Mechanic", "Medal", "Media", "Melody", "Melt", "Member", "Memory",
    "Mention", "Menu", "Mercy", "Merge", "Merit", "Merry", "Mesh", "Message",
    "Metal", "Method", "Middle", "Midnight", "Milk", "Million", "Mimic", "Mind",
    "Minimum", "Minor", "Minute", "Miracle", "Mirror", "Misery", "Miss", "Mistake",
    "Mix", "Mixed", "Mixture", "Mobile", "Model", "Modify", "Mom", "Moment",
    "Monitor", "Monkey", "Monster", "Month", "Moon", "Moral", "More", "Morning",
    "Mosquito", "Mother", "Motion", "Motor", "Mountain", "Mouse", "Move", "Movie",
    "Much", "Muffin", "Mule", "Multiply", "Muscle", "Museum", "Mushroom", "Music",
    "Must", "Mutual", "Myself", "Mystery", "Myth", "Naive", "Name", "Napkin",
    "Narrow", "Nasty", "Nation", "Nature", "Near", "Neck", "Need", "Negative",
    "Neglect", "Neither", "Nephew", "Nerve", "Nest", "Net", "Network", "Neutral",
    "Never", "News", "Next", "Nice", "Night", "Noble", "Noise", "Nominee",
    "Noodle", "Normal", "North", "Nose", "Notable", "Note", "Nothing", "Notice",
    "Novel", "Now", "Nuclear", "Number", "Nurse", "Nut", "Oak", "Obey",
    "Object", "Oblige", "Obscure", "Observe", "Obtain", "Obvious", "Occur", "Ocean",
    "October", "Odor", "Off", "Offer", "Office", "Often", "Oil", "Okay",
    "Old", "Olive", "Olympic", "Omit", "Once", "One", "Onion", "Online",
    "Only", "Open", "Opera", "Opinion", "Oppose", "Option", "Orange", "Orbit",
    "Orchard", "Order", "Ordinary", "Organ", "Orient", "Original", "Orphan", "Ostrich",
    "Other", "Outdoor", "Outer", "Output", "Outside", "Oval", "Oven", "Over",
    "Own", "Owner", "Oxygen", "Oyster", "Ozone", "Pact", "Paddle", "Page",
    "Pair", "Palace", "Palm", "Panda", "Panel", "Panic", "Panther", "Paper",
    "Parade", "Parent", "Park", "Parrot", "Party", "Pass", "Patch", "Path",
    "Patient", "Patrol", "Pattern", "Pause", "Pave", "Payment", "Peace", "Peanut",
    "Pear", "Peasant", "Pelican", "Pen", "Penalty", "Pencil", "People", "Pepper",
    "Perfect", "Permit", "Person", "Pet", "Phone", "Photo", "Phrase", "Physical",
    "Piano", "Picnic", "Picture", "Piece", "Pig", "Pigeon", "Pill", "Pilot",
    "Pink", "Pioneer", "Pipe", "Pistol", "Pitch", "Pizza", "Place", "Planet",
    "Plastic", "Plate", "Play", "Please", "Pledge", "Pluck", "Plug", "Plunge",
    "Poem", "Poet", "Point", "Polar", "Pole", "Police", "Pond", "Pony",
    "Pool", "Popular", "Portion", "Position", "Possible", "Post", "Potato", "Pottery",
    "Poverty", "Powder", "Power", "Practice", "Praise", "Predict", "Prefer", "Prepare",
    "Present", "Pretty", "Prevent", "Price", "Pride", "Primary", "Print", "Priority",
    "Prison", "Private", "Prize", "Problem", "Process", "Produce", "Profit", "Program",
    "Project", "Promote", "Proof", "Property", "Prosper", "Protect", "Proud", "Provide",
    "Public", "Pudding", "Pull", "Pulp", "Pulse", "Pumpkin", "Punch", "Pupil",
    "Puppy", "Purchase", "Purity", "Purpose", "Purse", "Push", "Put", "Puzzle",
    "Pyramid", "Quality", "Quantum", "Quarter", "Question", "Quick", "Quit", "Quiz",
    "Quote", "Rabbit", "Raccoon", "Race", "Rack", "Radar", "Radio", "Rail",
    "Rain", "Raise", "Rally", "Ramp", "Ranch", "Random", "Range", "Rapid",
    "Rare", "Rate", "Rather", "Raven", "Raw", "Razor", "Ready", "Real",
    "Reason", "Rebel", "Rebuild", "Recall", "Receive", "Recipe", "Record", "Recycle",
    "Reduce", "Reflect", "Reform", "Refuse", "Region", "Regret", "Regular", "Reject",
    "Relax", "Release", "Relief", "Rely", "Remain", "Remember", "Remind", "Remove",
    "Render", "Renew", "Rent", "Reopen", "Repair", "Repeat", "Replace", "Report",
    "Require", "Rescue", "Resemble", "Resist", "Resource", "Response", "Result", "Retire",
    "Retreat", "Return", "Reunion", "Reveal", "Review", "Reward", "Rhythm", "Rib",
    "Ribbon", "Rice", "Rich", "Ride", "Ridge", "Rifle", "Right", "Rigid",
    "Ring", "Riot", "Ripple", "Risk", "Ritual", "Rival", "River", "Road",
    "Roast", "Robot", "Robust", "Rocket", "Romance", "Roof", "Rookie", "Room",
    "Rose", "Rotate", "Rough", "Round", "Route", "Royal", "Rubber", "Rude",
    "Rug", "Rule", "Run", "Runway", "Rural", "Sad", "Saddle", "Sadness",
    "Safe", "Sail", "Salad", "Salmon", "Salon", "Salt", "Salute", "Same",
    "Sample", "Sand", "Satisfy", "Satoshi", "Sauce", "Sausage", "Save", "Say",
    "Scale", "Scan", "Scare", "Scatter", "Scene", "Scheme", "School", "Science",
    "Scissors", "Scorpion", "Scout", "Scrap", "Screen", "Script", "Scrub", "Sea",
    "Search", "Season", "Seat", "Second", "Secret", "Section", "Security", "Seed",
    "Seek", "Segment", "Select", "Sell", "Seminar", "Senior", "Sense", "Sentence",
    "Series", "Service", "Session", "Settle", "Setup", "Seven", "Shadow", "Shaft",
    "Shallow", "Share", "Shed", "Shell", "Sheriff", "Shield", "Shift", "Shine",
    "Ship", "Shiver", "Shock", "Shoe", "Shoot", "Shop", "Short", "Shoulder",
    "Shove", "Shrimp", "Shrug", "Shuffle", "Shy", "Sibling", "Sick", "Side",
    "Siege", "Sight", "Sign", "Silent", "Silk", "Silly", "Silver", "Similar",
    "Simple", "Since", "Sing", "Siren", "Sister", "Situate", "Six", "Size",
    "Skate", "Sketch", "Ski", "Skill", "Skin", "Skirt", "Skull", "Slab",
    "Slam", "Sleep", "Slender", "Slice", "Slide", "Slight", "Slim", "Slogan",
    "Slot", "Slow", "Slush", "Small", "Smart", "Smile", "Smoke", "Smooth",
    "Snack", "Snake", "Snap", "Sniff", "Snow", "Soap", "Soccer", "Social",
    "Sock", "Soda", "Soft", "Solar", "Soldier", "Solid", "Solution", "Solve",
    "Someone", "Song", "Soon", "Sorry", "Sort", "Soul", "Sound", "Soup",
    "Source", "South", "Space", "Spare", "Spatial", "Spawn", "Speak", "Special",
    "Speed", "Spell", "Spend", "Sphere", "Spice", "Spider", "Spike", "Spin",
    "Spirit", "Split", "Spoil", "Sponsor", "Spoon", "Sport", "Spot", "Spray",
    "Spread", "Spring", "Spy", "Square", "Squeeze", "Squirrel", "Stable", "Stadium",
    "Staff", "Stage", "Stairs", "Stamp", "Stand", "Start", "State", "Stay",
    "Steak", "Steel", "Stem", "Step", "Stereo", "Stick", "Still", "Sting",
    "Stock", "Stomach", "Stone", "Stool", "Story", "Stove", "Strategy", "Street",
    "Strike", "Strong", "Struggle", "Student", "Stuff", "Stumble", "Style", "Subject",
    "Submit", "Subway", "Success", "Such", "Sudden", "Suffer", "Sugar", "Suggest",
    "Suit", "Summer", "Sun", "Sunny", "Sunset", "Super", "Supply", "Supreme",
    "Sure", "Surface", "Surge", "Surprise", "Surround", "Survey", "Suspect", "Sustain",
    "Swallow", "Swamp", "Swap", "Swarm", "Swear", "Sweet", "Swift", "Swim",
    "Swing", "Switch", "Sword", "Symbol", "Symptom", "Syrup", "System", "Table",
    "Tackle", "Tag", "Tail", "Talent", "Talk", "Tank", "Tape", "Target",
    "Task", "Taste", "Tattoo", "Taxi", "Teach", "Team", "Tell", "Ten",
    "Tenant", "Tennis", "Tent", "Term", "Test", "Text", "Thank", "That",
    "Theme", "Then", "Theory", "There", "They", "Thing", "This", "Thought",
    "Three", "Thrive", "Throw", "Thumb", "Thunder", "Ticket", "Tide", "Tiger",
    "Tilt", "Timber", "Time", "Tiny", "Tip", "Tired", "Tissue", "Title",
    "Toast", "Tobacco", "Today", "Toddler", "Toe", "Together", "Toilet", "Token",
    "Tomato", "Tomorrow", "Tone", "Tongue", "Tonight", "Tool", "Tooth", "Top",
    "Topic", "Topple", "Torch", "Tornado", "Tortoise", "Toss", "Total", "Tourist",
    "Toward", "Tower", "Town", "Toy", "Track", "Trade", "Traffic", "Tragic",
    "Train", "Transfer", "Trap", "Trash", "Travel", "Tray", "Treat", "Tree",
    "Trend", "Trial", "Tribe", "Trick", "Trigger", "Trim", "Trip", "Trophy",
    "Trouble", "Truck", "True", "Truly", "Trumpet", "Trust", "Truth", "Try",
    "Tube", "Tuition", "Tumble", "Tuna", "Tunnel", "Turkey", "Turn", "Turtle",
    "Twelve", "Twenty", "Twice", "Twin", "Twist", "Two", "Type", "Typical",
    "Ugly", "Umbrella", "Unable", "Unaware", "Uncle", "Uncover", "Under", "Undo",
    "Unfair", "Unfold", "Unhappy", "Uniform", "Unique", "Unit", "Universe", "Unknown",
    "Unlock", "Until", "Unusual", "Unveil", "Update", "Upgrade", "Uphold", "Upon",
    "Upper", "Upset", "Urban", "Urge", "Usage", "Use", "Used", "Useful",
    "Useless", "Usual", "Utility", "Vacant", "Vacuum", "Vague", "Valid", "Valley",
    "Valve", "Van", "Vanish", "Vapor", "Various", "Vast", "Vault", "Vehicle",
    "Velvet", "Vendor", "Venture", "Venue", "Verb", "Verify", "Version", "Very",
    "Vessel", "Veteran", "Viable", "Vibrant", "Vicious", "Victory", "Video", "View",
    "Village", "Vintage", "Violin", "Virtual", "Virus", "Visa", "Visit", "Visual",
    "Vital", "Vivid", "Vocal", "Voice", "Void", "Volcano", "Volume", "Vote",
    "Voyage", "Wage", "Wagon", "Wait", "Walk", "Wall", "Walnut", "Want",
    "Warfare", "Warm", "Warrior", "Wash", "Wasp", "Waste", "Water", "Wave",
    "Way", "Wealth", "Weapon", "Wear", "Weasel", "Weather", "Web", "Wedding",
    "Weekend", "Weird", "Welcome", "West", "Wet", "Whale", "What", "Wheat",
    "Wheel", "When", "Where", "Whip", "Whisper", "Wide", "Width", "Wife",
    "Wild", "Will", "Win", "Window", "Wine", "Wing", "Wink", "Winner",
    "Winter", "Wire", "Wisdom", "Wise", "Wish", "Witness", "Wolf", "Woman",
    "Wonder", "Wood", "Wool", "Word", "Work", "World", "Worry", "Worth",
    "Wrap", "Wreck", "Wrestle", "Wrist", "Write", "Wrong", "Yard", "Year",
    "Yellow", "You", "Young", "Youth", "Zebra", "Zero", "Zone", "Zoo"
]


def _build_memorable_word_list():
    clean_words = []
    seen_lower = set()
    for word in _RAW_MEMORABLE_WORDS:
        lw = word.lower()
        if lw in seen_lower:
            continue
        if lw in COMMON_PASSWORDS_DICTIONARY:
            continue
        if contains_dictionary_word(lw):
            continue
        seen_lower.add(lw)
        clean_words.append(word)
    return tuple(clean_words)


MEMORABLE_WORDS = _build_memorable_word_list()
_MEMORABLE_WORDS_LOWER = frozenset(w.lower() for w in MEMORABLE_WORDS)
def _build_character_pool(
    use_upper, use_lower, use_digits, use_minus, use_underline,
    use_space, use_special, use_brackets, use_latin1, exclude_similar,
):
    upper = UPPER_CHARS
    lower = LOWER_CHARS
    digits = DIGIT_CHARS
    minus = MINUS_CHAR
    underline = UNDERLINE_CHAR
    space = SPACE_CHAR
    special = SPECIAL_CHARS
    brackets = BRACKET_CHARS
    latin1 = LATIN1_CHARS

    if exclude_similar:
        upper = "".join(c for c in upper if c not in SIMILAR_CHARS)
        lower = "".join(c for c in lower if c not in SIMILAR_CHARS)
        digits = "".join(c for c in digits if c not in SIMILAR_CHARS)
        special = "".join(c for c in special if c not in SIMILAR_CHARS)

    category_pairs = [
        (use_upper, upper),
        (use_lower, lower),
        (use_digits, digits),
        (use_minus, minus),
        (use_underline, underline),
        (use_space, space),
        (use_special, special),
        (use_brackets, brackets),
        (use_latin1, latin1),
    ]

    pool = "".join(char_set for is_active, char_set in category_pairs if is_active and char_set)
    available_letters = (upper if use_upper else "") + (lower if use_lower else "")
    return pool, category_pairs, available_letters


def unique_pool_size(
    use_upper, use_lower, use_digits, use_minus, use_underline,
    use_space, use_special, use_brackets, use_latin1, exclude_similar,
):
    pool, _, _ = _build_character_pool(
        use_upper, use_lower, use_digits, use_minus, use_underline,
        use_space, use_special, use_brackets, use_latin1, exclude_similar,
    )
    return len(set(pool))


def _cryptographic_sample(sequence, k):
    items = list(sequence)
    result = []
    for _ in range(k):
        idx = secrets.randbelow(len(items))
        result.append(items.pop(idx))
    return result


def _cryptographic_shuffle(items):
    for i in range(len(items) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        items[i], items[j] = items[j], items[i]


def _build_candidate_with_duplicates(category_pairs, pool, length):
    guaranteed = [
        secrets.choice(char_set) for is_active, char_set in category_pairs if is_active and char_set
    ]
    if length < len(guaranteed):
        candidate = [secrets.choice(pool) for _ in range(length)]
    else:
        filler = [secrets.choice(pool) for _ in range(length - len(guaranteed))]
        candidate = guaranteed + filler
    _cryptographic_shuffle(candidate)
    return candidate


def _build_candidate_without_duplicates(category_pairs, pool, length):
    used = set()
    guaranteed = []
    for is_active, char_set in category_pairs:
        if is_active and char_set:
            options = [c for c in char_set if c not in used]
            if options:
                chosen = secrets.choice(options)
                guaranteed.append(chosen)
                used.add(chosen)

    if length < len(guaranteed):
        candidate = _cryptographic_sample(guaranteed, length)
    else:
        remaining = [c for c in pool if c not in used]
        needed = length - len(guaranteed)
        filler = _cryptographic_sample(remaining, needed) if needed > 0 else []
        candidate = guaranteed + filler

    _cryptographic_shuffle(candidate)
    return candidate


def contains_all_active_categories(password, category_pairs):
    for is_active, char_set in category_pairs:
        if is_active and char_set and not any(c in char_set for c in password):
            return False
    return True


def generate_password(
    length,
    use_upper,
    use_lower,
    use_digits,
    use_minus,
    use_underline,
    use_space,
    use_special,
    use_brackets,
    use_latin1,
    exclude_similar,
    no_duplicates=False,
    no_sequential=False,
    no_start_digit_symbol=False,
):
    pool, category_pairs, available_letters = _build_character_pool(
        use_upper, use_lower, use_digits, use_minus, use_underline,
        use_space, use_special, use_brackets, use_latin1, exclude_similar,
    )

    if not pool:
        return ""

    if no_duplicates and length > len(set(pool)):
        return None

    max_attempts = 500
    last_candidate = None

    for _ in range(max_attempts):
        if no_duplicates:
            password_list = _build_candidate_without_duplicates(category_pairs, pool, length)
        else:
            password_list = _build_candidate_with_duplicates(category_pairs, pool, length)

        if no_start_digit_symbol and available_letters and password_list[0] not in available_letters:
            for j in range(1, len(password_list)):
                if password_list[j] in available_letters:
                    password_list[0], password_list[j] = password_list[j], password_list[0]
                    break

        password = "".join(password_list)
        last_candidate = password

        if no_sequential and contains_alphanumeric_sequence(password, min_length=3):
            continue

        if not contains_all_active_categories(password, category_pairs):
            continue

        return password
    return last_candidate
def generate_memorable_password(num_words, capitalize=True, add_number=False, random_separator=False):
    if num_words <= len(MEMORABLE_WORDS):
        chosen = _cryptographic_sample(MEMORABLE_WORDS, num_words)
    else:
        chosen = [secrets.choice(MEMORABLE_WORDS) for _ in range(num_words)]

    words = [w if capitalize else w.lower() for w in chosen]

    if add_number:
        number = str(secrets.randbelow(90) + 10)  # a 2-digit filler, e.g. "10".."99"
        insert_at = secrets.randbelow(len(words) + 1)
        words.insert(insert_at, number)

    if random_separator:
        separator = secrets.choice("-_.*+=#@~")
    else:
        separator = "-"

    return separator.join(words)


def generate_pin(length, easy_pattern=False, max_attempts=500):
    if easy_pattern:
        return "".join(secrets.choice(DIGIT_CHARS) for _ in range(length))

    if length > len(DIGIT_CHARS):
        return None

    last_candidate = None
    for _ in range(max_attempts):
        candidate = "".join(_cryptographic_sample(DIGIT_CHARS, length))
        last_candidate = candidate
        if not contains_alphanumeric_sequence(candidate, min_length=3):
            return candidate
    return last_candidate


def check_pin_birthdate(pin):
    if not pin or not pin.isdigit():
        return False, ""

    current_year = datetime.date.today().year
    min_year = 1900

    def is_year(s):
        return len(s) == 4 and min_year <= int(s) <= current_year

    def is_month(s):
        return 1 <= int(s) <= 12

    def is_day(s):
        return 1 <= int(s) <= 31

    n = len(pin)

    if n == 4:
        if is_year(pin):
            return True, "Looks like a birth year!"
        if is_day(pin[:2]) and is_month(pin[2:]):
            return True, "Looks like a day/month date!"
        if is_month(pin[:2]) and is_day(pin[2:]):
            return True, "Looks like a month/day date!"

    elif n == 6:
        if is_month(pin[:2]) and is_year(pin[2:]):
            return True, "Looks like a month/year date!"
        if is_year(pin[:4]) and is_month(pin[4:]):
            return True, "Looks like a year/month date!"
        if is_day(pin[:2]) and is_month(pin[2:4]):
            return True, "Looks like a day/month/year date!"
        if is_month(pin[:2]) and is_day(pin[2:4]):
            return True, "Looks like a month/day/year date!"
        if is_month(pin[2:4]) and is_day(pin[4:6]):
            return True, "Looks like a year/month/day date!"

    elif n == 8:
        if is_day(pin[:2]) and is_month(pin[2:4]) and is_year(pin[4:]):
            return True, "Looks like a full birth date!"
        if is_month(pin[:2]) and is_day(pin[2:4]) and is_year(pin[4:]):
            return True, "Looks like a full birth date!"
        if is_year(pin[:4]) and is_month(pin[4:6]) and is_day(pin[6:]):
            return True, "Looks like a full birth date!"

    return False, ""


def _memorable_uic_proxy(password):
    segments = re.findall(r"[A-Za-z]+|\d+|[^A-Za-z0-9]+", password)
    proxy_parts = []
    for seg in segments:
        if seg.isdigit():
            proxy_parts.append(seg)
        elif seg.isalpha():
            if seg.lower() in _MEMORABLE_WORDS_LOWER:
                proxy_parts.append(seg[0])
            else:
                proxy_parts.append(seg)
        else:
            proxy_parts.append(seg[0])
    return "".join(proxy_parts)
def evaluate_password(password):
    if not password:
        return 0, "Too short", TEXT_SECONDARY

    n_len = len(password)

    n_upper = sum(1 for c in password if c.isupper())
    n_lower = sum(1 for c in password if c.islower())
    n_digits = sum(1 for c in password if c.isdigit())
    n_symbols = sum(1 for c in password if not c.isalnum() and not c.isspace())

    score = 0
    score += n_len * 4

    if n_upper > 0 and n_upper < n_len:
        score += (n_len - n_upper) * 2

    if n_lower > 0 and n_lower < n_len:
        score += (n_len - n_lower) * 2

    if n_digits < n_len:
        score += n_digits * 4

    score += n_symbols * 6

    if n_len > 2:
        middle_part = password[1:-1]
        n_mid = sum(1 for c in middle_part if c.isdigit() or not c.isalnum())
        score += n_mid * 2

    req_items = [
        n_len >= 8,
        n_upper > 0,
        n_lower > 0,
        n_digits > 0,
        n_symbols > 0,
    ]
    met_reqs = sum(1 for item in req_items if item)
    if n_len >= 8 and met_reqs >= 4:
        score += met_reqs * 2

    if (n_upper + n_lower) == n_len:
        score -= n_len

    if n_digits == n_len:
        score -= n_len

    char_counts = {}
    for c in password.lower():
        char_counts[c] = char_counts.get(c, 0) + 1
    rep_deduction = sum(count - 1 for count in char_counts.values() if count > 1)
    score -= rep_deduction * 2

    consec_upper = sum(1 for i in range(n_len - 1) if password[i].isupper() and password[i + 1].isupper())
    score -= consec_upper * 2

    consec_lower = sum(1 for i in range(n_len - 1) if password[i].islower() and password[i + 1].islower())
    score -= consec_lower * 2

    consec_digits = sum(1 for i in range(n_len - 1) if password[i].isdigit() and password[i + 1].isdigit())
    score -= consec_digits * 2

    seq_letters = 0
    p_lower = password.lower()
    for i in range(n_len - 2):
        c1, c2, c3 = ord(p_lower[i]), ord(p_lower[i + 1]), ord(p_lower[i + 2])
        if (c1 + 1 == c2 and c2 + 1 == c3) or (c1 - 1 == c2 and c2 - 1 == c3):
            if p_lower[i].isalpha() and p_lower[i + 1].isalpha() and p_lower[i + 2].isalpha():
                seq_letters += 1
    score -= seq_letters * 3

    seq_digits = 0
    for i in range(n_len - 2):
        c1, c2, c3 = ord(password[i]), ord(password[i + 1]), ord(password[i + 2])
        if (c1 + 1 == c2 and c2 + 1 == c3) or (c1 - 1 == c2 and c2 - 1 == c3):
            if password[i].isdigit() and password[i + 1].isdigit() and password[i + 2].isdigit():
                seq_digits += 1
    score -= seq_digits * 3

    final_score = max(0, min(100, score))

    if final_score < 20:
        complexity = "Very weak"
        color = "#e5484d"
    elif final_score < 40:
        complexity = "Weak"
        color = "#f5a524"
    elif final_score < 60:
        complexity = "Fair"
        color = "#3b9edb"
    elif final_score < 80:
        complexity = "Strong"
        color = "#4f6df5"
    else:
        complexity = "Exceptional"
        color = "#2eb872"

    return final_score, complexity, color
def calculate_entropy(password):
    if not password:
        return 0.0, 0

    pool = 0
    has_lowercase = any(c.islower() and c not in LATIN1_CHARS for c in password)
    has_uppercase = any(c.isupper() and c not in LATIN1_CHARS for c in password)
    has_digits = any(c.isdigit() for c in password)
    has_spaces = any(c == " " for c in password)
    has_symbols = any(c in (SPECIAL_CHARS + BRACKET_CHARS + MINUS_CHAR + UNDERLINE_CHAR) for c in password)
    has_latin1 = any(c in LATIN1_CHARS for c in password)

    if has_lowercase:
        pool += 26
    if has_uppercase:
        pool += 26
    if has_digits:
        pool += 10
    if has_spaces:
        pool += 1
    if has_symbols:
        pool += len(set(SPECIAL_CHARS + BRACKET_CHARS + MINUS_CHAR + UNDERLINE_CHAR))
    if has_latin1:
        pool += len(LATIN1_CHARS)

    if pool == 0:
        pool = 1

    entropy = len(password) * math.log2(pool)
    return entropy, pool


def calculate_memorable_entropy(password):
    if not password:
        return 0.0, 0

    segments = re.findall(r"[A-Za-z]+|\d+", password)
    if not segments:
        return 0.0, 0

    word_pool = max(2, len(MEMORABLE_WORDS))
    total_bits = 0.0

    for seg in segments:
        if seg.isdigit():
            total_bits += len(seg) * math.log2(10)
        elif seg.lower() in _MEMORABLE_WORDS_LOWER:
            total_bits += math.log2(word_pool)
        else:
            seg_pool = 0
            if any(c.islower() for c in seg):
                seg_pool += 26
            if any(c.isupper() for c in seg):
                seg_pool += 26
            total_bits += len(seg) * math.log2(max(seg_pool, 2))
    if len(segments) > 1:
        seps = set(re.findall(r"[^A-Za-z0-9]", password))
        if seps and seps != {"-"}:
            total_bits += math.log2(9)

    return total_bits, word_pool
def estimate_crack_time(entropy):
    combinations = 2 ** entropy
    seconds = combinations / (2 * GUESSES_PER_SECOND)
    return seconds


def format_time(seconds):
    if seconds < 1:
        return "Instant"
    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365

    if seconds < 60:
        return f"{seconds:.0f} seconds"
    if minutes < 60:
        return f"{minutes:.1f} minutes"
    if hours < 24:
        return f"{hours:.1f} hours"
    if days < 365:
        return f"{days:.1f} days"
    if years < 1_000:
        return f"{years:.1f} years"
    if years < 1_000_000:
        return f"{years / 1_000:.1f} thousand years"
    if years < 1_000_000_000:
        return f"{years / 1_000_000:.1f} million years"
    if years < 1_000_000_000_000:
        return f"{years / 1_000_000_000:.1f} billion years"
    if years < 1_000_000_000_000_000:
        return f"{years / 1_000_000_000_000:.1f} trillion years"

    exponent = int(math.floor(math.log10(years)))
    mantissa = years / (10 ** exponent)
    return f"{mantissa:.2f} × 10^{exponent} years"
def evaluate_entropy(entropy):
    if entropy < 40:
        return "Very weak", "#e5484d"
    elif entropy < 60:
        return "Weak", "#f5a524"
    elif entropy < 80:
        return "Fair", "#3b9edb"
    elif entropy < 128:
        return "Strong", "#4f6df5"
    else:
        return "Exceptional", "#2eb872"


def evaluate_time(seconds):
    years = seconds / (86400 * 365)
    if years < 1:
        return "Very weak", "#e5484d"
    elif years < 10:
        return "Weak", "#f5a524"
    elif years < 100:
        return "Fair", "#3b9edb"
    elif years < 100_000:
        return "Strong", "#4f6df5"
    else:
        return "Exceptional", "#2eb872"
import tkinter.font as tkfont


def draw_round_rect(canvas, x1, y1, x2, y2, radius, corners=(True, True, True, True), **kwargs):
    max_r = min(abs(x2 - x1) / 2, abs(y2 - y1) / 2)
    tl, tr, br, bl = corners
    rtl = max(0, min(radius, max_r)) if tl else 0
    rtr = max(0, min(radius, max_r)) if tr else 0
    rbr = max(0, min(radius, max_r)) if br else 0
    rbl = max(0, min(radius, max_r)) if bl else 0
    points = [
        x1 + rtl, y1,
        x2 - rtr, y1,
        x2, y1,
        x2, y1 + rtr,
        x2, y2 - rbr,
        x2, y2,
        x2 - rbr, y2,
        x1 + rbl, y2,
        x1, y2,
        x1, y2 - rbl,
        x1, y1 + rtl,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, splinesteps=24, **kwargs)


class _AccentProxy:

    def __init__(self, card):
        self._card = card

    def configure(self, cnf=None, **kwargs):
        if cnf:
            kwargs.update(cnf)
        color = kwargs.pop("bg", None)
        if color is None:
            color = kwargs.pop("background", None)
        if color is not None:
            self._card.set_accent_color(color)

    config = configure


class RoundedCard(tk.Frame):

    def __init__(self, parent, outer_bg=BG, bg=CARD_BG, radius=16, padx=20, pady=16,
                 accent_color=None, accent_height=7):
        super().__init__(parent, bg=outer_bg, highlightthickness=0, bd=0)
        self._bg = bg
        self._radius = radius
        self._padx = padx
        self._pady = pady
        self._accent_color = accent_color
        self._accent_height = accent_height

        self.canvas = tk.Canvas(self, bg=outer_bg, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)
        self.pack_propagate(False)

        self.body = tk.Frame(self.canvas, bg=bg)
        self._win = self.canvas.create_window(0, 0, window=self.body, anchor="nw")

        self.canvas.bind("<Configure>", self._redraw)
        self.accent_bar = _AccentProxy(self)

    def set_accent_color(self, color):
        self._accent_color = color
        self._redraw()

    def _redraw(self, event=None):
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w < 4 or h < 4:
            return
        self.canvas.delete("card")
        if self._accent_color:
            draw_round_rect(
                self.canvas, 1, 1, w - 1, h - 1, self._radius,
                fill=self._accent_color, outline=self._accent_color, tags="card",
            )
            strip = max(0, min(self._accent_height, h - 2))
            draw_round_rect(
                self.canvas, 1, 1 + strip, w - 1, h - 1, self._radius,
                corners=(False, False, True, True),
                fill=self._bg, outline=self._bg, tags="card",
            )
        else:
            draw_round_rect(
                self.canvas, 1, 1, w - 1, h - 1, self._radius,
                fill=self._bg, outline=self._bg, tags="card",
            )
        self.canvas.tag_lower("card")
        self.canvas.coords(self._win, self._padx, self._pady)
        self.canvas.itemconfig(
            self._win,
            width=max(1, w - 2 * self._padx),
            height=max(1, h - 2 * self._pady),
        )

    def sync_size(self, extra_height=0, extra_width=0):
        self.update_idletasks()
        w = self.body.winfo_reqwidth() + 2 * self._padx + extra_width
        h = self.body.winfo_reqheight() + 2 * self._pady + extra_height
        self.configure(width=w, height=h)


class RoundedButton(tk.Canvas):

    def __init__(self, parent, text, command=None, bg=ACCENT, hover=ACCENT_DARK,
                 fg="#ffffff", font=None, height=46, radius=12, outer_bg=BG,
                 disabled_bg="#d2d2d7", disabled_fg="#9a9a9e"):
        super().__init__(parent, height=height, highlightthickness=0, bd=0,
                          bg=outer_bg, cursor="hand2")
        self.command = command
        self.text = text
        self.bg_color = bg
        self.hover_color = hover
        self.fg_color = fg
        self.font = font or (FONT_FAMILY, 12, "bold")
        self.radius = radius
        self.disabled_bg = disabled_bg
        self.disabled_fg = disabled_fg
        self._state = "normal"
        self._hovering = False

        self.bind("<Configure>", self._draw)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _draw(self, event=None):
        w = self.winfo_width()
        h = self.winfo_height()
        self.delete("all")
        if w < 4 or h < 4:
            return
        if self._state == "disabled":
            fill, fg = self.disabled_bg, self.disabled_fg
        else:
            fill = self.hover_color if self._hovering else self.bg_color
            fg = self.fg_color
        draw_round_rect(self, 1, 1, w - 1, h - 1, self.radius, fill=fill, outline=fill)
        self.create_text(w / 2, h / 2, text=self.text, fill=fg, font=self.font)

    def _on_enter(self, event=None):
        self._hovering = True
        self._draw()

    def _on_leave(self, event=None):
        self._hovering = False
        self._draw()

    def _on_click(self, event=None):
        if self._state == "disabled":
            return
        if self.command:
            self.command()

    def cget(self, key):
        if key == "text":
            return self.text
        if key == "state":
            return self._state
        return super().cget(key)

    __getitem__ = cget

    def configure(self, cnf=None, **kwargs):
        if cnf:
            kwargs.update(cnf)
        text = kwargs.pop("text", None)
        state = kwargs.pop("state", None)
        if kwargs:
            super().configure(**kwargs)
        if text is not None:
            self.text = text
        if state is not None:
            self._state = state
        if text is not None or state is not None:
            self._draw()

    config = configure


class ModernCheckbox(tk.Frame):

    def __init__(self, parent, text, variable, bg=CARD_BG, wraplength=200,
                 font=None, size=18):
        super().__init__(parent, bg=bg, cursor="hand2")
        self.variable = variable
        self._bg = bg
        self._size = size

        self.box = tk.Canvas(self, width=size, height=size, bg=bg,
                              highlightthickness=0, bd=0, cursor="hand2")
        self.box.pack(side="left", padx=(0, 8), pady=2)

        self.label = tk.Label(
            self, text=text, bg=bg, fg=TEXT_PRIMARY, font=font or (FONT_FAMILY, 10),
            anchor="w", justify="left", cursor="hand2",
        )
        if wraplength:
            self.label.configure(wraplength=wraplength)
        self.label.pack(side="left", fill="x", expand=True)

        for widget in (self, self.box, self.label):
            widget.bind("<Button-1>", self._toggle)

        self.variable.trace_add("write", self._on_var_changed)
        self._draw()

    def _on_var_changed(self, *_args):
        self._draw()

    def _toggle(self, event=None):
        self.variable.set(not self.variable.get())

    def _draw(self):
        self.box.delete("all")
        s = self._size
        if bool(self.variable.get()):
            draw_round_rect(self.box, 1, 1, s - 1, s - 1, 5, fill=ACCENT, outline=ACCENT)
            self.box.create_line(
                s * 0.27, s * 0.53, s * 0.42, s * 0.70, s * 0.76, s * 0.30,
                fill="#ffffff", width=2, capstyle="round", joinstyle="round",
            )
        else:
            draw_round_rect(self.box, 1, 1, s - 1, s - 1, 5, fill=self._bg, outline="#c7c7cc")


class SegmentedControl(tk.Canvas):

    def __init__(self, parent, options, on_change=None, outer_bg=BG,
                 track_bg="#e8e8ed", active_bg=CARD_BG, active_fg=TEXT_PRIMARY,
                 inactive_fg=TEXT_SECONDARY, font=None, height=42, radius=11):
        super().__init__(parent, height=height, highlightthickness=0, bd=0, bg=outer_bg)
        self.options = options  # list of (key, label)
        self.on_change = on_change
        self.track_bg = track_bg
        self.active_bg = active_bg
        self.active_fg = active_fg
        self.inactive_fg = inactive_fg
        self.font = font or (FONT_FAMILY, 11, "bold")
        self.radius = radius
        self.current = options[0][0]

        self.bind("<Configure>", self._draw)
        self.bind("<Button-1>", self._on_click)

    def set_current(self, key):
        self.current = key
        self._draw()

    def _segment_bounds(self, w, h):
        n = len(self.options)
        pad = 3
        seg_w = (w - 2 * pad) / n
        bounds = []
        for i in range(n):
            x1 = pad + i * seg_w
            x2 = pad + (i + 1) * seg_w
            bounds.append((x1, pad, x2, h - pad))
        return bounds

    def _draw(self, event=None):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 4 or h < 4:
            return
        draw_round_rect(self, 0, 0, w, h, self.radius, fill=self.track_bg, outline=self.track_bg)
        for (key, label), (x1, y1, x2, y2) in zip(self.options, self._segment_bounds(w, h)):
            if key == self.current:
                draw_round_rect(self, x1, y1, x2, y2, max(2, self.radius - 3),
                                 fill=self.active_bg, outline=self.active_bg)
            fg = self.active_fg if key == self.current else self.inactive_fg
            self.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=label, fill=fg, font=self.font)

    def _on_click(self, event):
        w = self.winfo_width()
        h = self.winfo_height()
        for (key, _label), (x1, y1, x2, y2) in zip(self.options, self._segment_bounds(w, h)):
            if x1 <= event.x <= x2:
                if key != self.current:
                    self.current = key
                    self._draw()
                    if self.on_change:
                        self.on_change(key)
                break


class ModernSlider(tk.Canvas):

    def __init__(self, parent, frm, to, variable, command=None, outer_bg=CARD_BG,
                 track_color="#e5e5ea", fill_color=ACCENT, knob_color="#ffffff",
                 height=28, knob_radius=9):
        super().__init__(parent, height=height, highlightthickness=0, bd=0,
                          bg=outer_bg, cursor="hand2")
        self.frm = frm
        self.to = to
        self.variable = variable
        self.command = command
        self.track_color = track_color
        self.fill_color = fill_color
        self.knob_color = knob_color
        self.knob_radius = knob_radius

        self.bind("<Configure>", self._draw)
        self.bind("<Button-1>", self._on_press)
        self.bind("<B1-Motion>", self._on_drag)

    def _value_to_x(self, w):
        pad = self.knob_radius + 3
        span = (self.to - self.frm) or 1
        frac = (self.variable.get() - self.frm) / span
        frac = min(1.0, max(0.0, frac))
        return pad + frac * (w - 2 * pad)

    def _x_to_value(self, x, w):
        pad = self.knob_radius + 3
        frac = (x - pad) / max(1, (w - 2 * pad))
        frac = min(1.0, max(0.0, frac))
        return int(round(self.frm + frac * (self.to - self.frm)))

    def _draw(self, event=None):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 4 or h < 4:
            return
        cy = h / 2
        pad = self.knob_radius + 3
        self.create_line(pad, cy, w - pad, cy, fill=self.track_color, width=4, capstyle="round")
        x = self._value_to_x(w)
        self.create_line(pad, cy, x, cy, fill=self.fill_color, width=4, capstyle="round")
        r = self.knob_radius
        self.create_oval(x - r, cy - r, x + r, cy + r, fill=self.knob_color, outline="#d0d0d5", width=1)

    def _set_from_event(self, event):
        w = self.winfo_width()
        value = self._x_to_value(event.x, w)
        if value != self.variable.get():
            self.variable.set(value)
            if self.command:
                self.command(value)
        self._draw()

    def _on_press(self, event):
        self._set_from_event(event)

    def _on_drag(self, event):
        self._set_from_event(event)


class RoundedProgressBar(tk.Canvas):

    def __init__(self, parent, outer_bg=CARD_BG, track_color="#e5e5ea",
                 fill_color=ACCENT, height=8, radius=4, maximum=100):
        super().__init__(parent, height=height, highlightthickness=0, bd=0, bg=outer_bg)
        self.track_color = track_color
        self.fill_color = fill_color
        self.radius = radius
        self.maximum = maximum
        self.value = 0
        self.bind("<Configure>", self._draw)

    def set_value(self, value, color=None):
        self.value = max(0, min(self.maximum, value))
        if color:
            self.fill_color = color
        self._draw()

    def _draw(self, event=None):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 4 or h < 4:
            return
        draw_round_rect(self, 0, 0, w, h, self.radius, fill=self.track_color, outline=self.track_color)
        frac = (self.value / self.maximum) if self.maximum else 0
        if self.value > 0:
            fw = max(h, w * frac)
            draw_round_rect(self, 0, 0, fw, h, self.radius, fill=self.fill_color, outline=self.fill_color)


class RoundedEntry(tk.Frame):

    def __init__(self, parent, outer_bg=BG, bg=CARD_BG, font=None,
                 fg=TEXT_PRIMARY, radius=14, height=58, justify="center",
                 min_font_size=9):
        super().__init__(parent, bg=outer_bg, highlightthickness=0, bd=0, height=height)

        self.canvas = tk.Canvas(self, bg=outer_bg, highlightthickness=0, bd=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)

        base_font = font or ("Courier", 14)
        self._font_family = base_font[0]
        self._base_size = base_font[1]
        self._min_font_size = min_font_size

        self.entry = tk.Entry(
            self, font=base_font, fg=fg, bg=bg, relief="flat",
            justify=justify, insertbackground=fg, highlightthickness=0, bd=0,
        )
        self.entry.place(relx=0.5, rely=0.5, anchor="center", relwidth=1, width=-44, height=30)

        self._bg = bg
        self._radius = radius
        tk.Frame.bind(self, "<Configure>", self._redraw)

    def _redraw(self, event=None):
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 4 or h < 4:
            return
        self.canvas.delete("entry_bg")
        draw_round_rect(
            self.canvas, 1, 1, w - 1, h - 1, self._radius,
            fill=self._bg, outline="#d6d6da", width=1, tags="entry_bg",
        )

    def fit_font(self, text):
        self.update_idletasks()
        avail = self.entry.winfo_width()
        if avail < 10:
            avail = max(self.winfo_width() - 44, 0)
        if avail < 10:
            avail = 380  # sane fallback before the window is first shown
        avail -= 10  # small breathing margin so text never touches the edge

        size = self._base_size
        if text:
            probe = tkfont.Font(family=self._font_family, size=size)
            while size > self._min_font_size and probe.measure(text) > avail:
                size -= 1
                probe.configure(size=size)
        self.entry.configure(font=(self._font_family, size))

    def get(self):
        return self.entry.get()

    def delete(self, first, last=None):
        return self.entry.delete(first, last)

    def insert(self, index, string):
        return self.entry.insert(index, string)

    def bind(self, sequence=None, func=None, add=None):
        return self.entry.bind(sequence, func, add)

    def configure(self, **kwargs):
        return self.entry.configure(**kwargs)

    config = configure
class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("PassForge")

        self._resolve_fonts()
        width, height = 1000, 820
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = int((screen_w - width) / 2)
        y = int((screen_h - height) / 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
        self.resizable(False, False)
        self.configure(bg=BG)
        self.length_var = tk.IntVar(value=16)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.minus_var = tk.BooleanVar(value=False)
        self.underline_var = tk.BooleanVar(value=False)
        self.space_var = tk.BooleanVar(value=False)
        self.special_var = tk.BooleanVar(value=False)
        self.brackets_var = tk.BooleanVar(value=False)
        self.latin1_var = tk.BooleanVar(value=False)
        self.similar_var = tk.BooleanVar(value=True)
        self.no_dup_var = tk.BooleanVar(value=False)
        self.no_seq_var = tk.BooleanVar(value=False)
        self.no_start_var = tk.BooleanVar(value=False)
        self.mem_length_var = tk.IntVar(value=5)
        self.mem_capitalize_var = tk.BooleanVar(value=True)
        self.mem_number_var = tk.BooleanVar(value=False)
        self.mem_separator_var = tk.BooleanVar(value=False)
        self.pin_length_var = tk.IntVar(value=6)
        self.pin_easy_var = tk.BooleanVar(value=False)
        self._pin_prev_length = self.pin_length_var.get()

        self._configure_styles()
        self._create_layout()
    def _resolve_fonts(self):
        try:
            available = set(tkfont.families(self))
        except Exception:
            available = set()

        ui_candidates = (
            "SF Pro Display", "SF Pro Text", ".AppleSystemUIFont",
            "Helvetica Neue", "Segoe UI", "Helvetica", "Arial",
        )
        mono_candidates = (
            "SF Mono", "Menlo", "Consolas", "Cascadia Code", "Courier New", "Courier",
        )

        self.font_ui = next((f for f in ui_candidates if f in available), FONT_FAMILY)
        self.font_mono = next((f for f in mono_candidates if f in available), "Courier")
    def _configure_styles(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("Root.TFrame", background=BG)
        style.configure("Card.TFrame", background=CARD_BG)

        style.configure(
            "Title.TLabel",
            background=BG,
            foreground=TEXT_PRIMARY,
            font=(self.font_ui, 19, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background=BG,
            foreground=TEXT_SECONDARY,
            font=(self.font_ui, 11),
        )
        style.configure(
            "CardHeading.TLabel",
            background=CARD_BG,
            foreground=TEXT_PRIMARY,
            font=(self.font_ui, 12, "bold"),
        )
        style.configure(
            "CardText.TLabel",
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
            font=(self.font_ui, 10),
        )
        style.configure(
            "CardValue.TLabel",
            background=CARD_BG,
            foreground=TEXT_PRIMARY,
            font=(self.font_ui, 11, "bold"),
        )
        self.style = style
    def _card(self, parent, title=None, expand=False, title_align="w",
              outer_pady=(0, 14), accent=False, radius=16, padx=20, pady=16):
        wrapper = tk.Frame(parent, bg=BG)
        wrapper.pack(fill="both" if expand else "x", expand=expand, pady=outer_pady)

        card = RoundedCard(
            wrapper, outer_bg=BG, bg=CARD_BG, radius=radius, padx=padx, pady=pady,
            accent_color=(BORDER if accent else None),
        )
        card.pack(fill="both" if expand else "x", expand=expand)

        if title:
            ttk.Label(card.body, text=title, style="CardHeading.TLabel").pack(
                anchor=title_align, pady=(0, 10)
            )

        return card
    def _create_layout(self):
        root_frame = ttk.Frame(self, style="Root.TFrame", padding=(24, 6))
        root_frame.pack(fill="both", expand=True)

        ttk.Label(root_frame, text="PassForge", style="Title.TLabel").pack(anchor="center")
        ttk.Label(
            root_frame,
            text="Create secure passwords, passphrases and PINs, and check their complexity",
            style="Subtitle.TLabel",
        ).pack(anchor="center", pady=(2, 5))

        divider = tk.Canvas(root_frame, width=64, height=4, bg=BG, highlightthickness=0, bd=0)
        divider.pack(pady=(0, 5))
        draw_round_rect(divider, 0, 0, 64, 4, 2, fill=ACCENT, outline=ACCENT)
        columns = ttk.Frame(root_frame, style="Root.TFrame")
        columns.pack(fill="x", expand=True)

        columns.columnconfigure(0, weight=1, uniform="equal_columns")
        columns.columnconfigure(1, weight=1, uniform="equal_columns")
        left_column = ttk.Frame(columns, style="Root.TFrame")
        left_column.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        right_column = ttk.Frame(columns, style="Root.TFrame")
        right_column.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        self._build_left_column(left_column)
        self._build_right_column(right_column)
    def _build_left_column(self, left_column):
        self._current_tab = "password"

        self.segmented = SegmentedControl(
            left_column,
            options=[("password", "Password"), ("memorable", "Memorable"), ("pin", "PIN")],
            on_change=self._handle_tab_change,
            outer_bg=BG,
            font=(self.font_ui, 11, "bold"), height=38,
        )
        self.segmented.pack(fill="x", pady=(0, 10))
        self.segmented.set_current("password")

        self.tab_container = tk.Frame(left_column, bg=BG)
        self.tab_container.pack(fill="x")

        self.tab_frames = {
            "password": tk.Frame(self.tab_container, bg=BG),
            "memorable": tk.Frame(self.tab_container, bg=BG),
            "pin": tk.Frame(self.tab_container, bg=BG),
        }

        self._build_password_tab(self.tab_frames["password"])
        self._build_memorable_tab(self.tab_frames["memorable"])
        self._build_pin_tab(self.tab_frames["pin"])

        self.tab_frames["password"].pack(fill="x")
        self.lbl_hint = ttk.Label(
            left_column,
            text="\u270e You can also type your own password here to check its strength.",
            background=BG,
            foreground=TEXT_SECONDARY,
            font=(self.font_ui, 9),
            wraplength=452,
            justify="left",
        )
        self.lbl_hint.pack(fill="x", pady=(6, 5))

        self.btn_generate = RoundedButton(
            left_column, text="Generate Password", command=self.on_generate,
            bg=ACCENT, hover=ACCENT_DARK, outer_bg=BG, font=(self.font_ui, 12, "bold"), height=42,
        )
        self.btn_generate.pack(fill="x", pady=(0, 6))

        self.txt_password = RoundedEntry(
            left_column, outer_bg=BG, bg=CARD_BG,
            font=(self.font_mono, 14), fg=TEXT_PRIMARY, height=52, min_font_size=9,
        )
        self.txt_password.pack(fill="x", pady=(0, 6))
        self.txt_password.bind("<KeyRelease>", self.on_manual_edit)
        self._entry_vcmd = (self.register(self._validate_entry_input), "%d", "%S")
        self.txt_password.config(validate="key", validatecommand=self._entry_vcmd)

        self.btn_copy = RoundedButton(
            left_column, text="Copy", command=self.on_copy,
            bg=ACCENT, hover=ACCENT_DARK, outer_bg=BG, font=(self.font_ui, 12, "bold"), height=42,
        )
        self.btn_copy.pack(fill="x", pady=(0, 6))
        self._sync_copy_button()

        self.btn_save = RoundedButton(
            left_column, text="Generate 10 passwords to a file", command=self.on_save_file,
            bg=SECOND_ACCENT, hover=SECOND_ACCENT_DARK, outer_bg=BG, font=(self.font_ui, 12, "bold"), height=42,
        )
        self.btn_save.pack(fill="x")
    def _build_password_tab(self, parent):
        card = self._card(parent, title="Password Options", expand=False, outer_pady=(4, 0), pady=13)
        body = card.body

        row_len = tk.Frame(body, bg=CARD_BG)
        row_len.pack(fill="x")
        self.lbl_length_title = ttk.Label(row_len, text="Length: 16 characters", style="CardValue.TLabel")
        self.lbl_length_title.pack(side="left")

        slider = ModernSlider(
            body, frm=4, to=50, variable=self.length_var,
            command=self._on_slider_change, outer_bg=CARD_BG, fill_color=ACCENT,
        )
        slider.pack(fill="x", pady=(6, 10))

        grid_wrap = tk.Frame(body, bg=CARD_BG)
        grid_wrap.pack(fill="x")
        grid_wrap.columnconfigure(0, weight=1, uniform="pw_cols")
        grid_wrap.columnconfigure(1, weight=1, uniform="pw_cols")

        opts_left = [
            ("Uppercase letters (A-Z)", self.upper_var),
            ("Lowercase letters (a-z)", self.lower_var),
            ("Digits (0-9)", self.digits_var),
            ("Hyphen (-)", self.minus_var),
            ("Underscore (_)", self.underline_var),
        ]
        opts_right = [
            ("Space ( )", self.space_var),
            ("Symbols (!@#$\u2026)", self.special_var),
            ("Brackets ([{(<)", self.brackets_var),
            ("Latin-1 (\u00c4, \u00b5, \u00a7\u2026)", self.latin1_var),
        ]

        for i, (label, var) in enumerate(opts_left):
            ModernCheckbox(
                grid_wrap, text=label, variable=var, bg=CARD_BG, wraplength=175,
                font=(self.font_ui, 10),
            ).grid(row=i, column=0, sticky="w", padx=(0, 10), pady=4)

        for i, (label, var) in enumerate(opts_right):
            ModernCheckbox(
                grid_wrap, text=label, variable=var, bg=CARD_BG, wraplength=175,
                font=(self.font_ui, 10),
            ).grid(row=i, column=1, sticky="w", pady=4)
        separator_row = max(len(opts_left), len(opts_right))
        sep_grid = tk.Frame(grid_wrap, bg=BORDER, height=1)
        sep_grid.grid(row=separator_row, column=0, columnspan=2, sticky="ew", pady=(5, 6))

        ModernCheckbox(
            grid_wrap, text="Exclude similar characters (i, I, 1, l, L, o, 0, O)",
            variable=self.similar_var, bg=CARD_BG, wraplength=380, font=(self.font_ui, 10),
        ).grid(row=separator_row + 1, column=0, columnspan=2, sticky="w", pady=3)

        ModernCheckbox(
            grid_wrap, text="No duplicate characters",
            variable=self.no_dup_var, bg=CARD_BG, wraplength=175, font=(self.font_ui, 10),
        ).grid(row=separator_row + 2, column=0, sticky="w", padx=(0, 10), pady=3)

        ModernCheckbox(
            grid_wrap, text="No sequences (abc, 789)",
            variable=self.no_seq_var, bg=CARD_BG, wraplength=175, font=(self.font_ui, 10),
        ).grid(row=separator_row + 3, column=0, sticky="w", padx=(0, 10), pady=3)

        ModernCheckbox(
            grid_wrap, text="Don't start with a digit or symbol",
            variable=self.no_start_var, bg=CARD_BG, wraplength=380, font=(self.font_ui, 10),
        ).grid(row=separator_row + 4, column=0, columnspan=2, sticky="w", pady=3)
        card.sync_size(extra_height=3)
        self._option_card_height = card.cget("height")
    def _build_memorable_tab(self, parent):
        card = self._card(parent, title="Memorable Word Options", expand=False, outer_pady=(4, 0), pady=13)
        body = card.body

        row_len = tk.Frame(body, bg=CARD_BG)
        row_len.pack(fill="x")
        self.lbl_mem_length_title = ttk.Label(row_len, text="Words: 5", style="CardValue.TLabel")
        self.lbl_mem_length_title.pack(side="left")

        slider = ModernSlider(
            body, frm=4, to=20, variable=self.mem_length_var,
            command=self._on_mem_slider_change, outer_bg=CARD_BG, fill_color=ACCENT,
        )
        slider.pack(fill="x", pady=(6, 10))

        grid_wrap = tk.Frame(body, bg=CARD_BG)
        grid_wrap.pack(fill="x")

        mem_checks = [
            ("Capitalize first letters", self.mem_capitalize_var),
            ("Add a number", self.mem_number_var),
            ("Random separator", self.mem_separator_var),
        ]
        for i, (label, var) in enumerate(mem_checks):
            ModernCheckbox(
                grid_wrap, text=label, variable=var, bg=CARD_BG, wraplength=380,
                font=(self.font_ui, 10),
            ).grid(row=i, column=0, sticky="w", pady=4)

        ttk.Label(
            body,
            text="Example: Nougat-Mercury-Filter-Pretzel-Mosaic",
            style="CardText.TLabel",
            wraplength=380,
            justify="left",
        ).pack(anchor="w", pady=(12, 0))
        card.configure(height=self._option_card_height)
    def _build_pin_tab(self, parent):
        card = self._card(parent, title="PIN Options", expand=False, outer_pady=(4, 0), pady=13)
        body = card.body

        row_len = tk.Frame(body, bg=CARD_BG)
        row_len.pack(fill="x")
        self.lbl_pin_length_title = ttk.Label(row_len, text="Digits: 6", style="CardValue.TLabel")
        self.lbl_pin_length_title.pack(side="left")

        slider = ModernSlider(
            body, frm=4, to=20, variable=self.pin_length_var,
            command=self._on_pin_slider_change, outer_bg=CARD_BG, fill_color=ACCENT,
        )
        slider.pack(fill="x", pady=(6, 10))

        grid_wrap = tk.Frame(body, bg=CARD_BG)
        grid_wrap.pack(fill="x")

        ModernCheckbox(
            grid_wrap, text="Easy-to-remember pattern (not secure)",
            variable=self.pin_easy_var, bg=CARD_BG, wraplength=380, font=(self.font_ui, 10),
        ).grid(row=0, column=0, sticky="w", pady=4)

        ttk.Label(
            body,
            text=(
                "By default, PINs avoid repeated digits and simple runs "
                "(like 1234).\nSecure mode supports up to 10 digits "
                "(one of each 0-9). Lengths above 10 automatically use "
                "the easy pattern."
            ),
            style="CardText.TLabel",
            wraplength=380,
            justify="left",
        ).pack(anchor="w", pady=(12, 0))
        card.configure(height=self._option_card_height)
    def _build_right_column(self, right_column):
        card_score = self._card(right_column, expand=True, outer_pady=(0, 6), accent=True, pady=9)
        self.accent_score = card_score.accent_bar

        wrap_score = tk.Frame(card_score.body, bg=CARD_BG)
        wrap_score.pack(expand=True, fill="x")

        ttk.Label(wrap_score, text="Overall Evaluation", style="CardHeading.TLabel").pack(
            anchor="center", pady=(0, 2)
        )
        ttk.Label(
            wrap_score,
            text="Combined score: complexity + entropy + crack time.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_score_value = ttk.Label(
            wrap_score, text="\u2014 / 10", font=(self.font_ui, 20, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_score_value.pack(anchor="center")

        self.lbl_score_status = ttk.Label(
            wrap_score, text="\u2014", font=(self.font_ui, 12, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_score_status.pack(anchor="center", pady=(1, 0))
        card_score.sync_size(extra_height=3)
        card_eval = self._card(right_column, expand=True, outer_pady=(0, 6), accent=True, pady=9)
        self.accent_m1 = card_eval.accent_bar

        wrap_m1 = tk.Frame(card_eval.body, bg=CARD_BG)
        wrap_m1.pack(expand=True, fill="x")

        ttk.Label(wrap_m1, text="Method 1: UIC (PasswordMeter)", style="CardHeading.TLabel").pack(
            anchor="center", pady=(0, 2)
        )
        ttk.Label(
            wrap_m1,
            text="Heuristic score based on character types, repetitions and sequences.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_score = ttk.Label(
            wrap_m1, text="Score: 0%", font=(self.font_ui, 11, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_score.pack(anchor="center")

        self.progress = RoundedProgressBar(
            wrap_m1, outer_bg=CARD_BG, track_color=BORDER, fill_color=ACCENT, height=8, radius=4,
        )
        self.progress.pack(fill="x", pady=(6, 6))

        self.lbl_complexity = ttk.Label(
            wrap_m1,
            text="Click generate or type a password\u2026",
            font=(self.font_ui, 12, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
            justify="center",
            anchor="center",
            wraplength=340,
        )
        self.lbl_complexity.pack(fill="x", pady=(0, 2))

        card_eval.sync_size(extra_height=3)
        card_entropy = self._card(right_column, expand=True, outer_pady=(0, 6), accent=True, pady=9)
        self.accent_m2 = card_entropy.accent_bar

        wrap_m2 = tk.Frame(card_entropy.body, bg=CARD_BG)
        wrap_m2.pack(expand=True, fill="x")

        ttk.Label(wrap_m2, text="Method 2: Entropy", style="CardHeading.TLabel").pack(
            anchor="center", pady=(0, 2)
        )
        ttk.Label(
            wrap_m2,
            text="How many attempts an attacker would need to guess the password.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_entropy_value = ttk.Label(
            wrap_m2, text="0.0 bits  (pool: 0 characters)", font=(self.font_ui, 11, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_entropy_value.pack(anchor="center")

        self.lbl_entropy_rating = ttk.Label(
            wrap_m2, text="\u2014", font=(self.font_ui, 12, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_entropy_rating.pack(anchor="center", pady=(1, 0))

        card_entropy.sync_size(extra_height=3)
        card_time = self._card(right_column, expand=True, outer_pady=(0, 0), accent=True, pady=9)
        self.accent_m3 = card_time.accent_bar

        wrap_m3 = tk.Frame(card_time.body, bg=CARD_BG)
        wrap_m3.pack(expand=True, fill="x")

        ttk.Label(wrap_m3, text="Method 3: Crack Time", style="CardHeading.TLabel").pack(
            anchor="center", pady=(0, 2)
        )
        ttk.Label(
            wrap_m3,
            text="Estimated time to crack via brute-force attack.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_time_value = ttk.Label(
            wrap_m3, text="\u2014", font=(self.font_ui, 11, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_time_value.pack(anchor="center")

        self.lbl_time_rating = ttk.Label(
            wrap_m3, text="\u2014", font=(self.font_ui, 12, "bold"),
            background=CARD_BG, foreground=TEXT_SECONDARY,
        )
        self.lbl_time_rating.pack(anchor="center", pady=(1, 0))

        card_time.sync_size(extra_height=3)
    def _on_slider_change(self, value):
        self.lbl_length_title.config(text=f"Length: {int(value)} characters")

    def _on_mem_slider_change(self, value):
        self.lbl_mem_length_title.config(text=f"Words: {int(value)}")

    def _on_pin_slider_change(self, value):
        length = int(value)
        self.lbl_pin_length_title.config(text=f"Digits: {length}")
        if length > 10 and self._pin_prev_length <= 10:
            self.pin_easy_var.set(True)
        self._pin_prev_length = length
    def _active_tab_name(self):
        return self._current_tab

    def _sync_copy_button(self):
        has_text = bool(self.txt_password.get())
        self.btn_copy.config(state="normal" if has_text else "disabled")

    def _reset_score_panels_to_placeholder(self):
        self.accent_m1.configure(bg=BORDER)
        self.accent_m2.configure(bg=BORDER)
        self.accent_m3.configure(bg=BORDER)
        self.accent_score.configure(bg=BORDER)
        self.lbl_score.config(text="Score: 0%", foreground=TEXT_SECONDARY)
        self.progress.set_value(0, TEXT_SECONDARY)
        self.lbl_complexity.config(
            text="Click generate or type a password\u2026", foreground=TEXT_SECONDARY
        )
        self.lbl_entropy_value.config(text="0.0 bits  (pool: 0 characters)", foreground=TEXT_SECONDARY)
        self.lbl_entropy_rating.config(text="\u2014", foreground=TEXT_SECONDARY)
        self.lbl_time_value.config(text="\u2014", foreground=TEXT_SECONDARY)
        self.lbl_time_rating.config(text="\u2014", foreground=TEXT_SECONDARY)
        self.lbl_score_value.config(text="\u2014 / 10", foreground=TEXT_SECONDARY)
        self.lbl_score_status.config(text="\u2014", foreground=TEXT_SECONDARY)

    def _handle_tab_change(self, tab_key):
        if tab_key == self._current_tab:
            return
        self.tab_frames[self._current_tab].pack_forget()
        self._current_tab = tab_key
        self.tab_frames[tab_key].pack(fill="x")

        labels = {
            "password": (
                "Generate Password",
                "Generate 10 passwords to a file",
                "\u270e You can also type your own password here to check its strength.",
            ),
            "memorable": (
                "Generate Word Combination",
                "Generate 10 word combinations to a file",
                "\u270e You can also type your own word combination here (letters, digits, hyphens).",
            ),
            "pin": (
                "Generate PIN",
                "Generate 10 PINs to a file",
                "\u270e You can also type your own PIN here (digits only).",
            ),
        }
        gen_text, save_text, hint_text = labels[tab_key]
        self.btn_generate.config(text=gen_text)
        self.btn_save.config(text=save_text)
        self.lbl_hint.config(text=hint_text)
        self._set_entry_text("")
        self._reset_score_panels_to_placeholder()
        self._sync_copy_button()
    def update_interface(self, password):
        active_tab = self._active_tab_name()
        if active_tab == "memorable" and password:
            uic_input = _memorable_uic_proxy(password)
        else:
            uic_input = password

        score, complexity, color = evaluate_password(uic_input)
        self.lbl_score.config(text=f"Score: {score}%", foreground=color)
        self.lbl_complexity.config(text=f"Complexity: {complexity}", foreground=color)
        self.progress.set_value(score, color)

        if not password:
            self.accent_m1.configure(bg=BORDER)
            self.accent_m2.configure(bg=BORDER)
            self.accent_m3.configure(bg=BORDER)
            self.accent_score.configure(bg=BORDER)
            self.lbl_entropy_value.config(text="0.0 bits  (pool: 0 characters)", foreground=TEXT_SECONDARY)
            self.lbl_entropy_rating.config(text="—", foreground=TEXT_SECONDARY)
            self.lbl_time_value.config(text="—", foreground=TEXT_SECONDARY)
            self.lbl_time_rating.config(text="—", foreground=TEXT_SECONDARY)
            self.lbl_score_value.config(text="— / 10", foreground=TEXT_SECONDARY)
            self.lbl_score_status.config(text="—", foreground=TEXT_SECONDARY)
            return

        self.accent_m1.configure(bg=color)
        if active_tab == "memorable":
            entropy, pool = calculate_memorable_entropy(password)
            entropy_text = f"{entropy:.1f} bits  (word pool: {pool})"
        else:
            entropy, pool = calculate_entropy(password)
            entropy_text = f"{entropy:.1f} bits  (pool: {pool} characters)"

        crack_seconds = estimate_crack_time(entropy)

        entropy_label, entropy_color = evaluate_entropy(entropy)
        time_label, time_color = evaluate_time(crack_seconds)

        self.lbl_entropy_value.config(text=entropy_text, foreground=entropy_color)
        self.lbl_entropy_rating.config(text=entropy_label, foreground=entropy_color)
        self.accent_m2.configure(bg=entropy_color)

        self.lbl_time_value.config(
            text=format_time(crack_seconds),
            foreground=time_color,
        )
        self.lbl_time_rating.config(text=time_label, foreground=time_color)
        self.accent_m3.configure(bg=time_color)
        is_birthdate, birthdate_message = (False, "")
        if active_tab == "pin":
            is_birthdate, birthdate_message = check_pin_birthdate(password)
        if active_tab == "memorable":
            is_weak, pattern_message = False, ""
        else:
            is_weak, pattern_message = check_weak_patterns(password)

        if is_birthdate:
            final_score = 1.0
            score_status = birthdate_message
            score_color = "#e5484d"
        elif is_weak:
            final_score = 1.0
            score_status = pattern_message
            score_color = "#e5484d"
        else:
            uic_sub_score = score / 10.0
            entropy_sub_score = min(10.0, (entropy / 128.0) * 10.0)

            crack_years = crack_seconds / (86400 * 365)
            if crack_years < 1:
                time_sub_score = max(1.0, crack_years * 2.0)
            else:
                time_sub_score = min(10.0, 5.0 + math.log10(max(1.0, crack_years)))

            final_score = round((uic_sub_score * 0.4) + (entropy_sub_score * 0.4) + (time_sub_score * 0.2), 1)
            final_score = max(1.0, min(10.0, final_score))

            if final_score < 3.0:
                score_status = "Very weak"
                score_color = "#e5484d"
            elif final_score < 5.0:
                score_status = "Weak"
                score_color = "#f5a524"
            elif final_score < 7.0:
                score_status = "Fair"
                score_color = "#3b9edb"
            elif final_score < 9.0:
                score_status = "Strong"
                score_color = "#4f6df5"
            else:
                score_status = "Exceptional"
                score_color = "#2eb872"

        self.lbl_score_value.config(text=f"Score {final_score} / 10", foreground=score_color)
        self.lbl_score_status.config(text=score_status, foreground=score_color)
        self.accent_score.configure(bg=score_color)

    def _validate_password_options(self):
        opts = [
            self.upper_var.get(),
            self.lower_var.get(),
            self.digits_var.get(),
            self.minus_var.get(),
            self.underline_var.get(),
            self.space_var.get(),
            self.special_var.get(),
            self.brackets_var.get(),
            self.latin1_var.get(),
        ]
        if not any(opts):
            messagebox.showwarning(
                "Warning", "You must check at least one character option!"
            )
            return False

        if self.no_start_var.get() and not (self.upper_var.get() or self.lower_var.get()):
            messagebox.showwarning(
                "Warning",
                "The \"Don't start with a digit/symbol\" option requires at least\n"
                "one of the Uppercase or Lowercase letters options to be checked.",
            )
            return False

        if self.no_dup_var.get():
            pool_size = unique_pool_size(
                self.upper_var.get(),
                self.lower_var.get(),
                self.digits_var.get(),
                self.minus_var.get(),
                self.underline_var.get(),
                self.space_var.get(),
                self.special_var.get(),
                self.brackets_var.get(),
                self.latin1_var.get(),
                self.similar_var.get(),
            )
            if self.length_var.get() > pool_size:
                messagebox.showwarning(
                    "Warning",
                    f"The requested length ({self.length_var.get()}) exceeds the number "
                    f"of unique\ncharacters available ({pool_size}) for the selected options.\n"
                    f"Reduce the length or check more character categories.",
                )
                return False

        return True

    def _generate_password_with_current_options(self):
        return generate_password(
            self.length_var.get(),
            self.upper_var.get(),
            self.lower_var.get(),
            self.digits_var.get(),
            self.minus_var.get(),
            self.underline_var.get(),
            self.space_var.get(),
            self.special_var.get(),
            self.brackets_var.get(),
            self.latin1_var.get(),
            self.similar_var.get(),
            self.no_dup_var.get(),
            self.no_seq_var.get(),
            self.no_start_var.get(),
        )

    def _validate_memorable_options(self):
        return True

    def _generate_memorable_with_current_options(self):
        return generate_memorable_password(
            self.mem_length_var.get(),
            capitalize=self.mem_capitalize_var.get(),
            add_number=self.mem_number_var.get(),
            random_separator=self.mem_separator_var.get(),
        )

    def _validate_pin_options(self):
        if not self.pin_easy_var.get() and self.pin_length_var.get() > 10:
            messagebox.showwarning(
                "Warning",
                "Secure PIN mode (no duplicate digits, no simple runs) supports a "
                "maximum of 10 digits, since there are only 10 unique digits (0-9).\n"
                "Enable \"Easy-to-remember pattern\" or reduce the length to 10 or fewer.",
            )
            return False
        return True

    def _generate_pin_with_current_options(self):
        return generate_pin(self.pin_length_var.get(), easy_pattern=self.pin_easy_var.get())

    def _current_tab_handlers(self):
        tab = self._active_tab_name()
        if tab == "password":
            return self._validate_password_options, self._generate_password_with_current_options
        if tab == "memorable":
            return self._validate_memorable_options, self._generate_memorable_with_current_options
        return self._validate_pin_options, self._generate_pin_with_current_options

    def on_generate(self):
        validate_fn, generate_fn = self._current_tab_handlers()
        if not validate_fn():
            return

        result = generate_fn()

        if result is None:
            messagebox.showwarning(
                "Warning",
                "The selected restrictions are incompatible with the chosen\n"
                "length/options. Adjust the options and try again.",
            )
            return

        self._set_entry_text(result)
        self.update_interface(result)
        self._sync_copy_button()

    def on_copy(self):
        password = self.txt_password.get()
        if not password:
            messagebox.showwarning(
                "Warning", "There is no password to copy. \nGenerate or type one first."
            )
            return

        self.clipboard_clear()
        self.clipboard_append(password)
        self.update()
        original_text = self.btn_copy["text"]
        self.btn_copy.config(text="Copied ✓")
        self.after(1200, lambda: self.btn_copy.config(text=original_text))

    def on_save_file(self):
        tab = self._active_tab_name()
        validate_fn, generate_fn = self._current_tab_handlers()

        default_names = {
            "password": "generated_passwords.txt",
            "memorable": "generated_word_combinations.txt",
            "pin": "generated_pins.txt",
        }

        if not validate_fn():
            return

        file_path = filedialog.asksaveasfilename(
            title="Save 10 generated items",
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("All files", "*.*")],
            initialfile=default_names[tab],
        )
        if not file_path:
            return

        generated_items = []
        for _ in range(10):
            item = generate_fn()
            if item is None:
                messagebox.showwarning(
                    "Warning",
                    "The selected restrictions are incompatible with the chosen\n"
                    "length/options. Adjust the options and try again.",
                )
                return
            generated_items.append(item)

        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(generated_items))
        except OSError as error:
            messagebox.showerror(
                "Error", f"Could not save the file:\n{error}"
            )
            return

        messagebox.showinfo(
            "Success", f"10 items were saved to:\n{file_path}"
        )

    def on_manual_edit(self, event):
        password = self.txt_password.get()
        self.txt_password.fit_font(password)
        self.update_interface(password)
        self._sync_copy_button()

    def _validate_entry_input(self, action, inserted):
        if action != "1":
            return True
        tab = self._active_tab_name()
        if tab == "memorable":
            return all(c.isalpha() or c.isdigit() or c == "-" for c in inserted)
        if tab == "pin":
            return inserted.isdigit()
        return True

    def _set_entry_text(self, text):
        self.txt_password.config(validate="none")
        self.txt_password.delete(0, tk.END)
        self.txt_password.insert(0, text)
        self.txt_password.fit_font(text)
        self.txt_password.config(validate="key", validatecommand=self._entry_vcmd)


def main():
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()