import math
import re
import secrets
import string
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


# ============================================================
#  COLOR PALETTE & STYLE
# ============================================================
BG = "#f4f5f7"
CARD_BG = "#ffffff"
BORDER = "#e2e4e9"
TEXT_PRIMARY = "#1f2430"
TEXT_SECONDARY = "#6b7280"
ACCENT = "#4f6df5"
ACCENT_DARK = "#3d55d1"
SECOND_ACCENT = "#7c3aed"
SECOND_ACCENT_DARK = "#6d28d9"

FONT_FAMILY = "Arial"


# ============================================================
#  CHARACTER SETS (defined once, used everywhere)
# ============================================================
UPPER_CHARS = string.ascii_uppercase
LOWER_CHARS = string.ascii_lowercase
DIGIT_CHARS = string.digits
MINUS_CHAR = "-"
UNDERLINE_CHAR = "_"
SPACE_CHAR = " "

# Symbols (without brackets - that's a separate category below).
# Contains exactly the required set: ! " # $ % & ' * + , . / : ; = ? @ ^ ~
# NOTE: backtick (`) and pipe (|) are permanently EXCLUDED (they never
# appear in any character set in the app).
SPECIAL_CHARS = "!\"#$%&'*+,./:;=?@^~"
BRACKET_CHARS = "[]{}()<>"
LATIN1_CHARS = "ÄäÖöÜüßµ¶§©®±"

SIMILAR_CHARS = "iI1lLo0O"

GUESSES_PER_SECOND = 100_000_000_000  # 100 billion/second


# ============================================================
#  WEAK PATTERN DETECTION - used STRICTLY for "Overall Evaluation"
#  ------------------------------------------------------------
#  NOTE: the tests below do NOT influence Method 1 (UIC), Method 2
#  (Entropy) or Method 3 (Crack time) - those remain 100% mathematical
#  calculations, unchanged. They are used EXCLUSIVELY to compute the
#  combined score in "Overall Evaluation", for cases where a password
#  is mathematically "strong" but in reality is trivial.
#
#  All structures are precomputed ONCE at startup and stored in a
#  frozenset => O(1) lookup, so checking on every keystroke is
#  instant, no matter how large the dictionary is.
# ============================================================

# --- Test 1: Password dictionary / very popular words -----------
# Base list with the most common passwords, first names and words,
# automatically extended with the numeric/symbolic suffixes most
# often appended in practice (e.g. "password" -> "password1",
# "password123", "password2024"...).
_BASE_PASSWORDS = [
    # -- classic / universal (inspired by common list styles such as
    #    SecLists "common-passwords", RockYou, Have I Been Pwned) --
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
    # -- common first/last names, general universal collection --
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
    # -- brands / pop culture / sports --
    "google", "facebook", "instagram", "snapchat", "whatsapp", "gmail",
    "yahoo", "hotmail", "outlook", "apple", "microsoft", "samsung",
    "playstation", "xbox", "nintendo", "steam", "twitter", "tiktok",
    "youtube", "netflix", "amazon", "spotify", "discord", "chelsea",
    "arsenal", "liverpool", "barcelona", "madrid", "juventus", "milan",
    "messi", "ronaldo", "mbappe", "neymar", "cristiano", "ferrari",
    "porsche", "mustang", "corvette", "harley", "yamaha",
    # -- nature / aesthetic --
    "sunflower", "daisy", "rose", "jasmine", "violet", "lavender",
    "cinnamon", "vanilla", "caramel", "strawberry", "blueberry", "coffee",
    "espresso", "latte", "mocha", "sunrise", "sunset", "twilight",
    "midnight", "horizon", "skyline", "galaxy", "universe", "cosmos",
    "saturn", "jupiter", "neptune", "comet", "meteor", "nebula",
    # -- aspirational / classic --
    "opensesame", "abracadabra", "checkmate", "touchdown", "homerun",
    "victory", "winner", "topgun", "goodtimes", "swagger", "boss",
    "kingpin", "crown", "throne", "empire", "kingdom", "castle",
    # -- tech / gaming --
    "hacker", "coder", "gamer", "noob", "checkpoint", "firewall",
    "database", "server", "runescape", "warcraft", "diablo", "overwatch",
    "tetris", "solitaire",
    # -- pop culture --
    "ironman", "wolverine", "thor", "hulk", "avengers", "marvel",
    "harrypotter", "hogwarts", "gryffindor", "skywalker", "vader", "yoda",
    "jedi", "pikachu", "naruto", "goku",
    # -- occupations / roles --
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
    # -- colors --
    "red", "blue", "green", "black", "white", "pink", "brown", "gray",
    "grey", "bronze", "crimson", "scarlet", "indigo", "magenta",
    "turquoise", "emerald", "sapphire", "ruby", "pearl", "amber", "jade",
    "coral", "ivory", "charcoal", "maroon", "navy", "teal", "olive",
    "beige",
    # -- days / months --
    "tuesday", "wednesday", "thursday", "saturday", "sunday", "january",
    "february", "march", "april", "june", "july", "august", "september",
    "october", "november", "december",
    # -- common surnames (RO + international) --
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
    "diaz", "hayes", "popescu", "ionescu", "georgescu", "vasilescu",
    "muresan", "dumitrescu",
    # -- animals --
    "elephant", "giraffe", "zebra", "gorilla", "rhino", "hippo",
    "cheetah", "leopard", "jaguar", "cobra", "shark", "whale", "octopus",
    "penguin", "koala", "kangaroo", "panda", "raccoon", "squirrel",
    "rabbit", "hamster", "turtle", "lizard", "frog", "owl", "hawk",
    "sparrow", "robin", "swan", "duck", "goose", "chicken", "rooster",
    "cow", "horse", "sheep", "goat", "donkey", "mouse", "rat", "bat",
    "spider", "scorpion", "wasp", "beetle", "husky", "poodle", "bulldog",
    "labrador", "beagle", "chihuahua", "siamese", "persian", "tabby",
    # -- aspirational adjectives --
    "amazing", "awesome", "brilliant", "fantastic", "gorgeous",
    "incredible", "magnificent", "spectacular", "wonderful", "perfect",
    "special", "unique", "creative", "clever", "smart", "brave",
    "strong", "powerful", "mighty", "epic", "legendary", "classic",
    "vintage", "modern", "future", "ancient", "mystic", "magical",
    "enchanted", "charmed", "lucky", "fortune", "fate", "karma",
    # -- food / drinks --
    "pizza", "burger", "sandwich", "pasta", "noodles", "sushi", "taco",
    "burrito", "cheese", "bacon", "sausage", "steak", "salad", "soup",
    "bread", "butter", "cream", "banana", "grape", "mango", "peach",
    "cherry", "melon", "lemon", "lime", "kiwi", "pineapple", "avocado",
    "tomato", "potato", "carrot", "onion", "garlic", "beer", "wine",
    "whiskey", "vodka", "tequila", "champagne", "cocktail", "juice",
    "soda", "donut", "pancake", "waffle", "muffin", "brownie", "pretzel",
    "popcorn", "candy", "lollipop", "marshmallow",
    # -- body / emotions (neutral) --
    "heart", "brain", "hand", "finger", "spirit", "soul", "mind",
    # -- sports / gaming --
    "trophy", "medal", "tournament", "league", "playoff", "rookie",
    "veteran", "stadium", "arena", "marathon", "sprint", "triathlon",
    # -- tech / internet --
    "download", "upload", "wireless", "bluetooth", "software",
    "hardware", "keyboard", "monitor", "printer", "scanner", "router",
    "modem", "browser", "website", "webpage", "username", "userid",
    "logon", "logoff", "signin", "signup", "backup", "restore",
    "update", "upgrade", "install", "reboot", "restart", "gigabyte",
    "megabyte", "terabyte", "broadband", "ethernet", "antivirus",
    "malware", "spyware", "ransomware", "phishing", "encryption",
    "algorithm", "blockchain", "bitcoin", "crypto", "ethereum",
    "litecoin", "dogecoin",
    # -- classic password structures --
    "1234567", "12344321", "1111111", "7654321", "1212121", "212121",
    "232323", "343434", "454545", "565656", "676767", "787878",
    "898989", "909090", "abcabc", "xyzxyz", "aaa111", "111aaa",
    "test1234", "temp1234", "demo1234", "guest1234", "user1234",
    "admin1234", "root1234", "newpass", "newpassword", "oldpassword",
    "mypassword", "yourpassword", "ourpassword", "thepassword",
    "hellothere", "generalkenobi", "opensource", "freeware", "shareware",
    # -- phrases without spaces --
    "letsgo", "goodluck", "goodnight", "goodmorning", "goodbye",
    "seeyou", "missyou", "thankyou", "yolo", "lol",
    # -- other common universal words --
    "office", "school", "college", "university", "kitchen", "bedroom",
    "bathroom", "garden", "house", "window", "apartment", "building",
    "village", "hometown", "paradise", "heaven", "utopia", "wonderland",
    "neverland", "fantasy", "adventure", "journey", "explorer",
    "traveler", "voyager", "pioneer", "frontier", "legacy", "triumph",
    "glory", "honor", "courage", "wisdom", "justice", "liberty",
    "harmony", "serenity", "tranquil", "peaceful", "blissful",
    # -- very common international names (women & men) --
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
    # -- cities, countries, geography (RO & global) --
    "london", "paris", "newyork", "tokyo", "berlin", "rome", "sydney", "moscow",
    "beijing", "dubai", "chicago", "miami", "boston", "dallas", "austin",
    "seattle", "denver", "atlanta", "toronto", "vancouver", "montreal", "mexico",
    "brazil", "canada", "america", "europe", "asia", "africa", "romania",
    "bucuresti", "cluj", "timisoara", "iasi", "brasov", "constanta", "craiova",
    "galati", "ploiesti", "oradea", "braila", "arad", "pitesti", "sibiu",
    "bacau", "targumures", "baiamare", "buzau", "botosani", "satumare", "suceava",
    "piatraneamt", "drobeta", "focsani", "targujiu", "tulcea", "targoviste",
    "resita", "bistrita", "slatina", "calarasi", "albaiulia", "giurgiu", "deva",
    "hunedoara", "zalau", "sfantugheorghe", "vaslui", "slobozia", "alexandria",
    "voluntari", "miercureaciuc", "amsterdam", "vienna", "prague", "warsaw",
    "budapest", "athens", "lisbon", "stockholm", "oslo", "helsinki", "copenhagen",
    "dublin", "brussels", "geneva", "zurich", "munich", "frankfurt", "hamburg",
    "naples", "venice", "istanbul", "ankara", "seoul", "bangkok", "singapore",
    "manila", "jakarta", "kualalumpur", "mumbai", "delhi", "calcutta", "chennai",
    "karachi", "lahore", "dhaka", "cairo", "lagos", "nairobi", "capetown",
    "pretoria", "johannesburg", "buenosaires", "lima", "bogota", "caracas",
    "santiago", "saopaulo", "riodejaneiro",
    # -- pop culture, movies, series, books, famous characters --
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
    # -- cars, brands, sports teams, athletes, esports --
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
    "sporting", "steaua", "dinamo", "rapid", "cfrcluj", "universitateacraiova",
    # -- gaming, computers, tech hardware, networking --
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
    # -- music (bands, artists, instruments) --
    "beatles", "queen", "nirvana", "metallica", "acdc", "pinkfloyd",
    "ledzeppelin", "rollingstones", "u2", "coldplay", "radiohead", "muse",
    "oasis", "blur", "rhem", "tupac", "snoopdogg", "drdre", "jayz",
    "beyonce", "rihanna", "drake", "kanye", "taylorswift", "ladygaga",
    "katyperry", "justinbieber", "edsheeran", "adele", "guitar", "piano",
    "drums", "bass", "violin", "cello", "flute", "trumpet", "saxophone",
    # -- common objects, phenomena, space, sizes --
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
    # -- adjectives, verbs, abstract concepts --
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
    # -- common Romanian words and phrases (frequent RO passwords) --
    "parola", "parola1", "parola123", "parolamea", "smecher", "bossul",
    "iubire", "ingeras", "frumusete", "pisica", "caine", "ursul", "lupul",
    "haiduc", "regele", "printesa", "printul", "baiat", "fata", "soare",
    "luna", "stele", "nebunu", "nebuna", "campion", "viata", "suflet",
    "inima", "teiubesc", "acasa", "familie", "noroc", "bani", "valoare",
    "forta", "putere", "frate", "sora", "mama", "tata", "baiatul", "fata",
    "printu", "zmeu", "baiatu", "steaua1986", "dinamo1948", "rapid1923",
    # -- keyboard patterns, number combos, common years --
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
    # -- Name + 123 / 2023 / 2024 combos (most vulnerable pattern) --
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
    # -- season and month combos + years --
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
    # -- IT equipment, databases & IoT default passwords (routers, cameras) --
    "adminadmin", "sysadmin", "administrator1", "superuser", "supervisor", "rootroot", "toortoor",
    "ubnt", "ubiquiti", "mikrotik", "cisco", "cisco123", "cisco1234", "oracle", "oracle123", "postgres",
    "mysql", "sql", "sa", "system", "manager", "support", "service", "operator", "developer", "engineer",
    "pi", "raspberry", "raspberrypi", "alpine", "centos", "ubuntu", "debian", "kali", "fedora", "linux",
    "windows", "windows123", "apple123", "macbook123", "huawei", "zte", "tp-link", "d-link", "netgear",
    "linksys", "asus", "belkin", "zyxel", "epson", "brother", "canon", "hp", "lexmark", "xerox",
    "camera", "ipcam", "webcam", "video", "admin123456", "12345admin", "passwordadmin", "adminpassword",
    # -- zodiac signs, astrology and space (very common) --
    "aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
    "aquarius", "pisces", "aries123", "taurus123", "gemini123", "cancer123", "leo123", "virgo123",
    "libra123", "scorpio123", "sagittarius123", "capricorn123", "aquarius123", "pisces123",
    "zodiac", "astrology", "horoscope", "sun", "moon", "stars", "planet", "galaxy", "milkyway", "universe",
    "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "asteroid",
    # -- international brands (food, stores, products) --
    "cocacola", "pepsi", "sprite", "fanta", "7up", "redbull", "monster", "gatorade", "starbucks",
    "mcdonalds", "kfc", "burgerking", "subway", "dominos", "pizzahut", "tacobell", "wendys",
    "nestle", "cadbury", "hershey", "mars", "snickers", "twix", "kitkat", "oreo", "milka",
    "walmart", "target", "costco", "ikea", "tesco", "carrefour", "auchan", "kaufland", "lidl", "aldi",
    "zara", "hm", "mango", "bershka", "pullandbear", "stradivarius", "levis", "diesel", "guess",
    "loreal", "nivea", "dove", "pantene", "gillette", "colgate", "crest", "oralb", "sensodyne",
    # -- expressions, mild insults and feelings (often vented in passwords) --
    "crazy", "stupid", "idiot", "dumb", "loser", "lazy", "boring", "tired", "angry", "mad",
    "badboy", "badgirl", "playboy", "playgirl", "sexyboy", "sexygirl", "hotboy", "hotgirl",
    "fuckyou", "fucky0u", "bullshit", "crap", "damn", "damnit", "bitch", "bastard", "asshole",
    "sucks", "thissucks", "ihateyou", "ihatework", "ihateschool", "ihatemylife", "leavemealone",
    "whatever123", "idontcare", "idontknow", "nobody", "someone", "anyone", "everyone", "nothing",
    # -- advanced keyboard patterns, shifts and zigzags --
    "1qaz", "2wsx", "3edc", "4rfv", "5tgb", "6yhn", "7ujm", "8ikl", "9ol.", "0p;/",
    "1qaz2wsx3edc", "qazwsxedcrfv", "plmoknijb", "okmijnuhb", "wsxedcrfv", "tgbyhnujm",
    "zaq12wsxcde3", "mko0nji9bhu8", "qweasdczx", "123qweasdzxc", "zxcvbnm,./", "asdfghjkl;'",
    "qwertyuiop[]", "1234567890-=", "!@#$%^&*()", "!@#$%^&*()_+", "qazwsx123", "wsxedc123",
    "asdf123", "fdsa", "rewq", "trewq", "ytrewq", "vcxza", "gfdsa", "hgfdsa", "jhgfds",
    "poiuytrewq", "lkjhgfdsa", "mnbvcxz", "0987654321qaz", "1234567890qwerty", "1q2w3e4r5t",
    # -- passions, hobbies and activities --
    "music", "dance", "sing", "paint", "draw", "read", "write", "travel", "photography",
    "fitness", "gym", "workout", "muscle", "yoga", "pilates", "crossfit", "bodybuilding",
    "running", "swimming", "cycling", "hiking", "climbing", "camping", "fishing", "hunting",
    "football123", "soccer123", "tennis", "golf", "rugby", "cricket", "boxing", "wrestling",
    "mma", "ufc", "judo", "karate", "taekwondo", "kungfu", "jiujitsu", "surfing", "skating",
    "snowboarding", "skiing", "chess", "poker", "casino123", "blackjack", "roulette", "lottery",
    # -- financial, crypto and money terms --
    "money123", "cash123", "dollar", "euro", "pound", "franc", "yen", "rupee", "ruble", "peso",
    "bitcoin123", "crypto123", "ethereum123", "dogecoin123", "shiba", "solana", "cardano", "ripple",
    "wallet123", "invest", "trading", "stocks", "bonds", "forex", "wealth", "millionaire", "billionaire",
    "bank", "banking", "finance", "credit", "debit", "visa", "mastercard", "paypal", "revolut",
    # -- extended Romanian words and variations --
    "romania123", "bucuresti123", "cluj123", "timisoara123", "iasi123", "brasov123", "constanta123",
    "parolamea123", "parolanoua", "parolaveche", "parola2023", "parola2024", "parola2025",
    "boss123", "smecher123", "valoare123", "frate123", "iubire123", "ingeras123", "suflet123",
    "steaua", "fcsb", "dinamo", "rapid", "craiova", "cfr", "poli", "uta", "ucluj",
    "mamasi tata", "familia", "copiii", "baiatulmeu", "fatamea", "sotia", "sotul", "iubitul", "iubita",
    "masina", "casa", "vila", "apartament", "caine123", "pisica123", "ursul123", "lupul123",
    "bere", "vin", "tuica", "palinca", "sarmale", "mici", "gratar", "petrecere", "chef",
    "vacanta", "mare", "munte", "soare123", "vara", "iarna", "toamna", "primavara",
    # -- "password" formats in other languages --
    "motdepasse", "wachtwoord", "haslo", "lozinka", "heslo", "jelszo", "salasana", "adgangskode",
    "passord", "losenord", "contrasenya", "parool", "slaptazodis", "parole", "parola123",
    # -- recent and future years in various combos --
    "20232023", "20242024", "20252025", "20262026", "20202020", "20212021", "20222022",
    "2023!", "2024!", "2025!", "2026!", "123456789", "9876543210", "0123456789",
    "10203040", "11223344", "22334455", "33445566", "44556677", "55667788", "66778899",
    "696969", "69696969", "131313", "141414", "151515", "161616", "171717", "181818", "191919",
    # -- phone numbers (common patterns) --
    "0722222222", "0733333333", "0744444444", "0755555555", "0766666666", "0777777777",
    "0788888888", "0799999999", "0123456789", "0000000000", "1111111111", "9999999999"
]

# Common numeric/symbolic suffixes, plus EVERY year from 2000 up to the
# current year - covers passwords like "name2015", "word2026".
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


# --- Test 2: Keyboard patterns (adjacent key sequences) -------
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


# --- Test 3: "Word + Year" pattern (e.g. andreea1998, alex2023) --------
_NAME_YEAR_PATTERN = re.compile(r"[A-Za-zĂÂÎȘȚăâîșțŞşŢţ]{3,}(\d{4})")


def contains_name_year_pattern(password):
    for match in _NAME_YEAR_PATTERN.finditer(password):
        year = int(match.group(1))
        if 1940 <= year <= 2035:
            return True
    return False


# --- Test 4: Dictionary word EMBEDDED anywhere in the password -
# Test 1 only checks the EXACT match of the whole password against the
# dictionary - that's why "barcelonapro1235abcde" slipped through
# undetected, even though it clearly contains the word "barcelona".
# This test scans ALL substrings of the password and compares them
# against the base words (>=4 characters, to avoid false positives on
# words that are too short).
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


# --- Test 5: Pure alphabetic/numeric sequences (e.g. "abcde",
# "6789", "9876") - complements Test 2, which detects ONLY keyboard
# adjacency (like "qwerty"), not pure alphabetic progressions that
# aren't necessarily adjacent on a keyboard (e.g. "abcde").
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


# --- Additional (bonus) tests ---------------------------------------
_LEET_SUBSTITUTIONS = {
    "@": "a", "4": "a", "3": "e", "1": "i", "!": "i", "0": "o",
    "$": "s", "5": "s", "7": "t", "+": "t",
}


def normalize_leet(password_lower):
    return "".join(_LEET_SUBSTITUTIONS.get(c, c) for c in password_lower)


def contains_repeated_block(password_lower, min_block_length=2):
    """Detects passwords made of a short block repeated in full
    (e.g. 'abcabc', '12121212', 'xyzxyzxyz')."""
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
    """
    Runs the "trivial password" tests in order and stops at the first
    one that triggers (fail-fast).
    Returns (is_weak: bool, message: str).
    """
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


# ============================================================
#  PASSWORD GENERATION LOGIC
# ============================================================
def _build_character_pool(
    use_upper, use_lower, use_digits, use_minus, use_underline,
    use_space, use_special, use_brackets, use_latin1, exclude_similar,
):
    """Builds the pool of active characters + the list of
    (active, char_set) pairs + the subset of available letters (for
    the 'don't start with digit/symbol' option)."""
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
    """Number of UNIQUE characters available - used to validate the
    'No duplicate characters' option before generation."""
    pool, _, _ = _build_character_pool(
        use_upper, use_lower, use_digits, use_minus, use_underline,
        use_space, use_special, use_brackets, use_latin1, exclude_similar,
    )
    return len(set(pool))


def _cryptographic_sample(sequence, k):
    """Picks k DISTINCT elements from a sequence, using only
    'secrets' (CSPRNG) - without the 'random' module, for consistency
    with the rest of the code (passwords = security context)."""
    items = list(sequence)
    result = []
    for _ in range(k):
        idx = secrets.randbelow(len(items))
        result.append(items.pop(idx))
    return result


def _cryptographic_shuffle(items):
    """Fisher-Yates shuffle using secrets.randbelow (CSPRNG)."""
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
    """Explicit safety check: for EVERY category checked by the user
    (e.g. Symbols, Digits, Latin-1...), the password must contain at
    least one character from that category. If a checked category is
    missing from the result, the password is rejected and generation
    is retried (see the loop in generate_password).
    """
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
        # Impossible: more characters requested than unique characters
        # available in the selected set.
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

    # The chosen restrictions are extremely strict for the selected
    # length/character set; return the best candidate found, which is
    # better than a silent failure.
    return last_candidate


# --- SCORE EVALUATION ALGORITHM (PASSWORDMETER / UIC SYSTEM) ---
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


# ============================================================
#  METHOD 2: ENTROPY (bits)
# ============================================================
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


# ============================================================
#  METHOD 3: ESTIMATED CRACK TIME (brute-force)
# ============================================================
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


# ============================================================
#  QUALITATIVE VERDICT
# ============================================================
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


# ============================================================
#  GRAPHICAL INTERFACE (TKINTER)
# ============================================================
class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("PassForge")

        # Center the window on screen.
        width, height = 860, 680
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()

        x = int((screen_w - width) / 2)
        y = int((screen_h - height) / 2)

        self.geometry(f"{width}x{height}+{x}+{y}")

        # Fixed-size window: disable resizing and, implicitly, the
        # maximize/fullscreen button - the two-column layout doesn't
        # look good stretched across the whole screen.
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

        # Additional generation rules.
        self.no_dup_var = tk.BooleanVar(value=False)
        self.no_seq_var = tk.BooleanVar(value=False)
        self.no_start_var = tk.BooleanVar(value=False)

        self._configure_styles()
        self._create_layout()

    # --------------------------------------------------------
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
            font=(FONT_FAMILY, 18, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background=BG,
            foreground=TEXT_SECONDARY,
            font=(FONT_FAMILY, 10),
        )
        style.configure(
            "CardHeading.TLabel",
            background=CARD_BG,
            foreground=TEXT_PRIMARY,
            font=(FONT_FAMILY, 11, "bold"),
        )
        style.configure(
            "CardText.TLabel",
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
            font=(FONT_FAMILY, 9),
        )
        style.configure(
            "Check.TCheckbutton",
            background=CARD_BG,
            foreground=TEXT_PRIMARY,
            font=(FONT_FAMILY, 9),
        )
        style.map(
            "Check.TCheckbutton",
            background=[("active", CARD_BG)],
        )

        style.configure(
            "Accent.Horizontal.TScale",
            background=CARD_BG,
            troughcolor=BORDER,
        )

        style.configure(
            "Accent.TButton",
            background=ACCENT,
            foreground="#ffffff",
            font=(FONT_FAMILY, 11, "bold"),
            padding=(14, 10),
            borderwidth=0,
        )
        style.map(
            "Accent.TButton",
            background=[("active", ACCENT_DARK), ("pressed", ACCENT_DARK)],
        )

        # Separate style for the export-to-file button, so it stands
        # out visually from the other actions.
        style.configure(
            "Secondary.TButton",
            background=SECOND_ACCENT,
            foreground="#ffffff",
            font=(FONT_FAMILY, 11, "bold"),
            padding=(14, 10),
            borderwidth=0,
        )
        style.map(
            "Secondary.TButton",
            background=[("active", SECOND_ACCENT_DARK), ("pressed", SECOND_ACCENT_DARK)],
        )

        style.configure(
            "Score.Horizontal.TProgressbar",
            troughcolor=BORDER,
            background=ACCENT,
            thickness=10,
        )

        style.configure(
            "Password.TEntry",
            fieldbackground="#ffffff",
            font=("Consolas", 13),
            padding=10,
        )

        # Cache the style reference so we don't create a new ttk.Style
        # on every keystroke (performance optimization).
        self.style = style

    # --------------------------------------------------------
    def _card(self, parent, title=None, expand=False, title_align="w", outer_pady=(0, 12), accent=False):
        outer = tk.Frame(parent, bg=BORDER)
        outer.pack(fill="both" if expand else "x", expand=expand, pady=outer_pady)

        accent_bar = None
        if accent:
            # Thin bar, dynamically colored based on the section's
            # result (green/blue/red etc.) - a quick visual cue,
            # without icons or emoji, in the same minimalist spirit.
            accent_bar = tk.Frame(outer, bg=BORDER, height=3)
            accent_bar.pack(fill="x", side="top")

        inner = tk.Frame(outer, bg=CARD_BG)
        inner.pack(fill="both", expand=True, padx=1, pady=(0 if accent else 1, 1))

        content = ttk.Frame(inner, style="Card.TFrame", padding=(18, 14))
        content.pack(fill="both", expand=True)

        if title:
            ttk.Label(content, text=title, style="CardHeading.TLabel").pack(
                anchor=title_align, pady=(0, 4)
            )

        content.accent_bar = accent_bar
        return content

    # --------------------------------------------------------
    def _create_layout(self):
        root_frame = ttk.Frame(self, style="Root.TFrame", padding=(20, 16))
        root_frame.pack(fill="both", expand=True)

        ttk.Label(root_frame, text="PassForge", style="Title.TLabel").pack(
            anchor="center"
        )
        ttk.Label(
            root_frame,
            text="Create secure passwords and check their complexity",
            style="Subtitle.TLabel",
        ).pack(anchor="center", pady=(4, 10))

        tk.Frame(root_frame, bg=ACCENT, width=56, height=3).pack(pady=(0, 16))

        columns = ttk.Frame(root_frame, style="Root.TFrame")
        columns.pack(fill="both", expand=True)

        columns.columnconfigure(0, weight=1, uniform="equal_columns")
        columns.columnconfigure(1, weight=1, uniform="equal_columns")
        columns.rowconfigure(0, weight=1)

        left_column = ttk.Frame(columns, style="Root.TFrame")
        left_column.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        right_column = ttk.Frame(columns, style="Root.TFrame")
        right_column.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        # ============================================================
        #  LEFT COLUMN
        # ============================================================
        card_opt = self._card(left_column, "Password Options", expand=False)
        card_opt.configure(padding=(18, 10))

        row_len = ttk.Frame(card_opt, style="Card.TFrame")
        row_len.pack(fill="x")

        self.lbl_length_title = ttk.Label(
            row_len, text="Length: 16 characters", style="CardText.TLabel"
        )
        self.lbl_length_title.pack(side="left")

        slider = ttk.Scale(
            card_opt,
            from_=4,
            to=50,
            variable=self.length_var,
            orient="horizontal",
            style="Accent.Horizontal.TScale",
            command=self._on_slider_change,
        )
        slider.pack(fill="x", pady=(6, 12))

        grid_wrap = ttk.Frame(card_opt, style="Card.TFrame")
        grid_wrap.pack(anchor="center")

        opts_left = [
            ("Uppercase letters (A-Z)", self.upper_var),
            ("Lowercase letters (a-z)", self.lower_var),
            ("Digits (0-9)", self.digits_var),
            ("Hyphen (-)", self.minus_var),
            ("Underscore (_)", self.underline_var),
        ]
        opts_right = [
            ("Space ( )", self.space_var),
            ("Symbols (!@#$…)", self.special_var),
            ("Brackets ([{(<)", self.brackets_var),
            ("Latin-1 (Ä, µ, §…)", self.latin1_var),
        ]

        for i, (label, var) in enumerate(opts_left):
            ttk.Checkbutton(
                grid_wrap, text=label, variable=var, style="Check.TCheckbutton"
            ).grid(row=i, column=0, sticky="w", padx=(0, 20), pady=2)

        for i, (label, var) in enumerate(opts_right):
            ttk.Checkbutton(
                grid_wrap, text=label, variable=var, style="Check.TCheckbutton"
            ).grid(row=i, column=1, sticky="w", pady=2)

        # The remaining options are added to the SAME grid (grid_wrap),
        # on the same two columns as "Uppercase" / "Space" etc., so
        # they line up perfectly with the checkboxes above.
        separator_row = max(len(opts_left), len(opts_right))
        sep_grid = tk.Frame(grid_wrap, bg=BORDER, height=1)
        sep_grid.grid(row=separator_row, column=0, columnspan=2, sticky="ew", pady=(8, 8))

        ttk.Checkbutton(
            grid_wrap,
            text="Exclude similar characters (i, I, 1, l, L, o, 0, O)",
            variable=self.similar_var,
            style="Check.TCheckbutton",
        ).grid(row=separator_row + 1, column=0, columnspan=2, sticky="w", pady=2)

        # "No sequences" sits below "No duplicate characters", on the
        # same column (0), instead of sitting next to it on column 1 -
        # this way the left column's height ends up closer to the
        # right column's (with its four evaluation cards).
        ttk.Checkbutton(
            grid_wrap,
            text="No duplicate characters",
            variable=self.no_dup_var,
            style="Check.TCheckbutton",
        ).grid(row=separator_row + 2, column=0, sticky="w", padx=(0, 20), pady=2)

        ttk.Checkbutton(
            grid_wrap,
            text="No sequences (abc, 789)",
            variable=self.no_seq_var,
            style="Check.TCheckbutton",
        ).grid(row=separator_row + 3, column=0, sticky="w", padx=(0, 20), pady=2)

        ttk.Checkbutton(
            grid_wrap,
            text="Don't start with a digit or symbol",
            variable=self.no_start_var,
            style="Check.TCheckbutton",
        ).grid(row=separator_row + 4, column=0, sticky="w", padx=(0, 20), pady=2)

        ttk.Button(
            left_column,
            text="Generate password",
            style="Accent.TButton",
            command=self.on_generate,
        ).pack(fill="x", pady=(0, 12))

        self.txt_password = ttk.Entry(
            left_column, style="Password.TEntry", justify="center"
        )
        self.txt_password.pack(fill="x", pady=(0, 12))
        self.txt_password.bind("<KeyRelease>", self.on_manual_edit)

        self.btn_copy = ttk.Button(
            left_column,
            text="Copy",
            style="Accent.TButton",
            command=self.on_copy,
        )
        self.btn_copy.pack(fill="x", pady=(0, 10))

        ttk.Button(
            left_column,
            text="Generate 10 passwords to a file",
            style="Secondary.TButton",
            command=self.on_save_file,
        ).pack(fill="x", pady=(0, 12))

        # ============================================================
        #  RIGHT COLUMN
        #  (Overall Evaluation + Methods 1-3 - four shorter cards
        #  stacked vertically, so they all fit without clipping)
        # ============================================================

        # --- Overall Evaluation (centered content) ---
        card_score = self._card(right_column, title=None, expand=True, title_align="center", outer_pady=(0, 8), accent=True)
        self.accent_score = card_score.accent_bar
        card_score.configure(padding=(14, 8))

        wrap_score = ttk.Frame(card_score, style="Card.TFrame")
        wrap_score.pack(expand=True, fill="x")

        ttk.Label(
            wrap_score, text="Overall Evaluation", style="CardHeading.TLabel"
        ).pack(anchor="center", pady=(0, 2))

        ttk.Label(
            wrap_score,
            text="Combined score: complexity + entropy + crack time.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_score_value = ttk.Label(
            wrap_score,
            text="— / 10",
            font=(FONT_FAMILY, 14, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_score_value.pack(anchor="center")

        self.lbl_score_status = ttk.Label(
            wrap_score,
            text="—",
            font=(FONT_FAMILY, 11, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_score_status.pack(anchor="center", pady=(1, 0))

        # --- Method 1: UIC (centered content) ---
        card_eval = self._card(right_column, title=None, expand=True, title_align="center", outer_pady=(0, 8), accent=True)
        self.accent_m1 = card_eval.accent_bar
        card_eval.configure(padding=(14, 8))

        wrap_m1 = ttk.Frame(card_eval, style="Card.TFrame")
        wrap_m1.pack(expand=True, fill="x")

        ttk.Label(
            wrap_m1, text="Method 1: UIC (PasswordMeter)", style="CardHeading.TLabel"
        ).pack(anchor="center", pady=(0, 2))

        ttk.Label(
            wrap_m1,
            text="Heuristic score based on character types, repetitions and sequences.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_score = ttk.Label(
            wrap_m1,
            text="Score: 0%",
            font=(FONT_FAMILY, 10, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_score.pack(anchor="center")

        self.progress = ttk.Progressbar(
            wrap_m1,
            style="Score.Horizontal.TProgressbar",
            orient="horizontal",
            length=100,
            mode="determinate",
            maximum=100,
        )
        self.progress.pack(fill="x", pady=(4, 4))

        self.lbl_complexity = ttk.Label(
            wrap_m1,
            text="Click generate or type a password…",
            font=(FONT_FAMILY, 11, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
            justify="center",
            anchor="center",
            wraplength=340,
        )
        self.lbl_complexity.pack(fill="x", pady=(0, 2))

        # --- Method 2: Entropy (centered content) ---
        card_entropy = self._card(right_column, title=None, expand=True, title_align="center", outer_pady=(0, 8), accent=True)
        self.accent_m2 = card_entropy.accent_bar
        card_entropy.configure(padding=(14, 8))

        wrap_m2 = ttk.Frame(card_entropy, style="Card.TFrame")
        wrap_m2.pack(expand=True, fill="x")

        ttk.Label(
            wrap_m2, text="Method 2: Entropy", style="CardHeading.TLabel"
        ).pack(anchor="center", pady=(0, 2))

        ttk.Label(
            wrap_m2,
            text="How many attempts an attacker would need to guess the password.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_entropy_value = ttk.Label(
            wrap_m2,
            text="0.0 bits  (pool: 0 characters)",
            font=(FONT_FAMILY, 10, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_entropy_value.pack(anchor="center")

        self.lbl_entropy_rating = ttk.Label(
            wrap_m2,
            text="—",
            font=(FONT_FAMILY, 11, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_entropy_rating.pack(anchor="center", pady=(1, 0))

        # --- Method 3: Crack time (centered content) ---
        card_time = self._card(right_column, title=None, expand=True, title_align="center", outer_pady=(0, 14), accent=True)
        self.accent_m3 = card_time.accent_bar
        card_time.configure(padding=(14, 8))

        wrap_m3 = ttk.Frame(card_time, style="Card.TFrame")
        wrap_m3.pack(expand=True, fill="x")

        ttk.Label(
            wrap_m3, text="Method 3: Crack Time", style="CardHeading.TLabel"
        ).pack(anchor="center", pady=(0, 2))

        ttk.Label(
            wrap_m3,
            text="Estimated time to crack via brute-force attack.",
            style="CardText.TLabel",
            justify="center",
            anchor="center",
            wraplength=340,
        ).pack(anchor="center", pady=(0, 2))

        self.lbl_time_value = ttk.Label(
            wrap_m3,
            text="—",
            font=(FONT_FAMILY, 10, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_time_value.pack(anchor="center")

        self.lbl_time_rating = ttk.Label(
            wrap_m3,
            text="—",
            font=(FONT_FAMILY, 11, "bold"),
            background=CARD_BG,
            foreground=TEXT_SECONDARY,
        )
        self.lbl_time_rating.pack(anchor="center", pady=(1, 0))

    # --------------------------------------------------------
    def _on_slider_change(self, value):
        self.lbl_length_title.config(
            text=f"Length: {int(float(value))} characters"
        )

    def update_interface(self, password):
        score, complexity, color = evaluate_password(password)
        self.lbl_score.config(text=f"Score: {score}%", foreground=color)
        self.lbl_complexity.config(text=f"Complexity: {complexity}", foreground=color)
        self.progress["value"] = score

        self.style.configure("Score.Horizontal.TProgressbar", background=color)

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

        entropy, pool = calculate_entropy(password)
        crack_seconds = estimate_crack_time(entropy)

        entropy_label, entropy_color = evaluate_entropy(entropy)
        time_label, time_color = evaluate_time(crack_seconds)

        self.lbl_entropy_value.config(
            text=f"{entropy:.1f} bits  (pool: {pool} characters)",
            foreground=entropy_color,
        )
        self.lbl_entropy_rating.config(text=entropy_label, foreground=entropy_color)
        self.accent_m2.configure(bg=entropy_color)

        self.lbl_time_value.config(
            text=format_time(crack_seconds),
            foreground=time_color,
        )
        self.lbl_time_rating.config(text=time_label, foreground=time_color)
        self.accent_m3.configure(bg=time_color)

        # --- FINAL SCORE CALCULATION (1 - 10) ---
        # First check whether the password fails the trivial-pattern
        # tests. If so, cap the score sharply below 2, regardless of
        # the mathematical scores above (which remain unchanged on
        # the individual cards on the right).
        is_weak, pattern_message = check_weak_patterns(password)

        if is_weak:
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

    # --------------------------------------------------------
    def _validate_options(self):
        """Checks the current options before generating/saving.
        Returns True if everything is valid; otherwise shows a
        warning explaining the issue and returns False."""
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

    def _generate_with_current_options(self):
        """Generates a password using exactly the options currently
        checked in the interface. Returns None if the restrictions
        are impossible to satisfy with the chosen length."""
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

    def on_generate(self):
        if not self._validate_options():
            return

        password = self._generate_with_current_options()

        if password is None:
            messagebox.showwarning(
                "Warning",
                "The selected restrictions are incompatible with the chosen\n"
                "length/character set. Adjust the options and try again.",
            )
            return

        self.txt_password.delete(0, tk.END)
        self.txt_password.insert(0, password)
        self.update_interface(password)

        # Generating a password enables the copy button.
        self.btn_copy.config(state="normal")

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

        # Brief visual feedback on the button, without a dialog that
        # interrupts the flow.
        original_text = self.btn_copy["text"]
        self.btn_copy.config(text="Copied ✓")
        self.after(1200, lambda: self.btn_copy.config(text=original_text))

    def on_save_file(self):
        if not self._validate_options():
            return

        file_path = filedialog.asksaveasfilename(
            title="Save 10 generated passwords",
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("All files", "*.*")],
            initialfile="generated_passwords.txt",
        )
        if not file_path:
            # User closed the dialog without choosing a location.
            return

        generated_passwords = []
        for _ in range(10):
            password = self._generate_with_current_options()
            if password is None:
                messagebox.showwarning(
                    "Warning",
                    "The selected restrictions are incompatible with the chosen\n"
                    "length/character set. Adjust the options and try again.",
                )
                return
            generated_passwords.append(password)

        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(generated_passwords))
        except OSError as error:
            messagebox.showerror(
                "Error", f"Could not save the file:\n{error}"
            )
            return

        messagebox.showinfo(
            "Success", f"10 passwords were saved to:\n{file_path}"
        )

    def on_manual_edit(self, event):
        password = self.txt_password.get()
        self.update_interface(password)

        # The user started typing manually in the field - enable the
        # copy button.
        self.btn_copy.config(state="normal")


def main():
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()