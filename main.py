!pip install ipywidgets
from IPython.display import display, HTML, Image, clear_output
import ipywidgets as widgets
import random

# --- Game Data ---
eras = [
    {"name": "Ancient Egypt - Geometry of the Pyramids", "subject": "Math", "image": "https://upload.wikimedia.org/wikipedia/commons/e/e3/Kheops-Pyramid.jpg"},
    {"name": "Elizabethan England - Theatrical Riddles", "subject": "Literature", "image": "https://upload.wikimedia.org/wikipedia/commons/0/0b/William_Shakespeare_1609.jpg"},
    {"name": "Industrial Revolution - The Chemistry Lab", "subject": "Science", "image": "https://upload.wikimedia.org/wikipedia/commons/e/e6/Laboratory_equipment.jpg"},
    {"name": "Age of Discovery - Mapping & Sequence", "subject": "History", "image": "https://upload.wikimedia.org/wikipedia/commons/3/37/World_Map_1689.JPG"}
]

player = {"name": "", "title": "", "shards": 0, "unlocked": ["Math"], "completed": [], "current_era": None, "current_q": 0, "current_score": 0}

# --- Question Pools ---
math_pool = [
    ("2 + 3 = ?", "5", ["5", "6", "4", "7"]),
    ("5 + 7 = ?", "12", ["12", "13", "11", "10"]),
    ("10 - 4 = ?", "6", ["6", "5", "7", "8"]),
    ("8 + 6 = ?", "14", ["14", "13", "15", "16"]),
    ("3 × 4 = ?", "12", ["12", "14", "10", "8"]),
    ("9 - 5 = ?", "4", ["4", "5", "3", "2"]),
    ("7 × 2 = ?", "14", ["14", "12", "16", "18"]),
    ("15 ÷ 3 = ?", "5", ["5", "4", "6", "3"]),
    ("6 × 6 = ?", "36", ["36", "30", "42", "40"]),
    ("20 - 8 = ?", "12", ["12", "14", "10", "15"])
]

literature_pool = [
    ("'To be, or not to __'?", "be", ["be", "see", "do", "go"]),
    ("Who wrote 'Romeo and Juliet'?", "Shakespeare", ["Shakespeare", "Hemingway", "Rowling", "Seuss"]),
    ("Shakespeare's theater?", "Globe", ["Globe", "Circle", "Royal", "Star"]),
    ("In a play, people who act are?", "Actors", ["Actors", "Singers", "Writers", "Dancers"]),
    ("Poems often have what?", "Rhymes", ["Rhymes", "Math", "Wheels", "Maps"]),
    ("Fiction means?", "Made up", ["Made up", "Real", "Science", "Math"]),
    ("Main person in a story?", "Protagonist", ["Protagonist", "Villain", "Author", "Reader"]),
    ("Who wrote 'Harry Potter'?", "J.K. Rowling", ["J.K. Rowling", "Dr. Seuss", "Shakespeare", "Twain"]),
    ("Stories for kids are called?", "Fairy tales", ["Fairy tales", "Reports", "Journals", "Essays"]),
    ("Opposite of fiction?", "Non-fiction", ["Non-fiction", "Fantasy", "Drama", "Comedy"])
]

science_pool = [
    ("H + O = ?", "water", ["water", "salt", "acid", "steam"]),
    ("Plants breathe in?", "Carbon Dioxide", ["Carbon Dioxide", "Oxygen", "Nitrogen", "Helium"]),
    ("The Sun is a...?", "Star", ["Star", "Planet", "Asteroid", "Comet"]),
    ("Ice is which state?", "Solid", ["Solid", "Liquid", "Gas", "Plasma"]),
    ("We breathe in?", "Oxygen", ["Oxygen", "Carbon Dioxide", "Hydrogen", "Helium"]),
    ("Largest planet?", "Jupiter", ["Jupiter", "Mars", "Earth", "Saturn"]),
    ("Boiling water turns to?", "Steam", ["Steam", "Ice", "Cloud", "Mist"]),
    ("What do bees make?", "Honey", ["Honey", "Milk", "Juice", "Nectar"]),
    ("Smallest unit of life?", "Cell", ["Cell", "Atom", "Molecule", "Organ"]),
    ("What force pulls us down?", "Gravity", ["Gravity", "Magnetism", "Wind", "Friction"])
]

history_pool = [
    ("Which came first?", "Pyramids", ["Pyramids", "Moon landing", "Industrial Revolution", "Printing press"]),
    ("First US President?", "George Washington", ["George Washington", "Abraham Lincoln", "Thomas Edison", "Franklin"]),
    ("Titanic sank in?", "1912", ["1912", "1905", "1898", "1920"]),
    ("Great Wall is in?", "China", ["China", "India", "Egypt", "Peru"]),
    ("First man on moon?", "Neil Armstrong", ["Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin", "Elon Musk"]),
    ("Where were the Olympics born?", "Greece", ["Greece", "Rome", "Egypt", "China"]),
    ("Who discovered America (Europeans)?", "Christopher Columbus", ["Christopher Columbus", "Vikings", "Magellan", "Marco Polo"]),
    ("Ancient writing in Egypt?", "Hieroglyphics", ["Hieroglyphics", "Cuneiform", "Alphabet", "Runes"]),
    ("Year World War II ended?", "1945", ["1945", "1939", "1918", "1950"]),
    ("Empire led by Julius Caesar?", "Roman", ["Roman", "Greek", "Persian", "Ottoman"])
]

mini_games = {
    "Math": lambda: random.choice(math_pool),
    "Literature": lambda: random.choice(literature_pool),
    "Science": lambda: random.choice(science_pool),
    "History": lambda: random.choice(history_pool)
}

# Penalty system: -1 shard if wrong
def check_answer(ans, correct):
    clear_output()
    if ans.lower() == correct.lower():
        player["current_score"] += 1
        display(HTML(f"<h3 style='color:green;'>Correct!</h3>"))
    else:
        player["shards"] = max(0, player["shards"] - 1)
        display(HTML(f"<h3 style='color:red;'>Incorrect!</h3><p>The correct answer was <b>{correct}</b>. You lost 1 shard! 😢</p>"))

    if player["current_q"] < 10:
        cont_btn = widgets.Button(description="Next Question")
        cont_btn.on_click(lambda _: ask_question())
        display(cont_btn)
    else:
        end_miniquest()


# --- Game Logic ---
def start_game(_):
    player["name"] = name_box.value.strip() or "Trainee"
    player["shards"] = 0
    player["title"] = ""
    player["unlocked"] = ["Math"]
    player["completed"] = []
    clear_output()
    show_status()

def show_status():
    clear_output()
    title_display = f" ({player['title']})" if player['title'] else ""
    display(HTML(f"<h2>ChronoQuest</h2><b>Player:</b> {player['name']}{title_display} | <b>Shards:</b> {player['shards']}"))

    for i, era in enumerate(eras):
        locked = era["subject"] not in player["unlocked"]
        done = era["name"] in player["completed"]

        if not locked and not done:
            btn = widgets.Button(description=era['name'], layout=widgets.Layout(width="100%"))
            btn.style.button_color = None
            btn.on_click(lambda _, idx=i: play_era(idx))
            display(btn)
        else:
            color = "#888" if locked else "#00aa00"
            btn_html = f"<button style='background:none;border:2px solid {color};color:{color};font-weight:bold;width:100%;padding:8px;font-size:14px;'>{era['name']}</button>"
            display(widgets.HTML(value=btn_html))

    shop_btn = widgets.Button(description="🛒 Chrono Shard Shop")
    shop_btn.on_click(lambda _: open_shop())
    display(shop_btn)

    if len(player["completed"]) == len(eras):
        show_ultimate_award()

def play_era(era_index):
    player["current_era"] = era_index
    player["current_q"] = 0
    player["current_score"] = 0
    ask_question()

def ask_question():
    clear_output()
    era = eras[player["current_era"]]
    player["current_q"] += 1
    display(HTML(f"<h3>{era['name']}</h3><p>Question {player['current_q']} of 10</p>"))
    display(Image(url=era["image"], width=400))
    question, answer, options = mini_games[era["subject"]]()
    random.shuffle(options)
    display(HTML(f"<p>{question}</p>"))
    for opt in options:
        btn = widgets.Button(description=opt, layout=widgets.Layout(width="200px"))
        btn.style.button_color = None
        btn.on_click(lambda _, ans=opt, correct=answer: check_answer(ans, correct))
        display(btn)

def check_answer(ans, correct):
    clear_output()
    if ans.lower() == correct.lower():
        player["current_score"] += 1
        display(HTML(f"<h3 style='color:green;'>Correct!</h3>"))
    else:
        player["shards"] = max(0, player["shards"] - 1)
        display(HTML(f"<h3 style='color:red;'>Incorrect!</h3><p>The correct answer was <b>{correct}</b>.<br>You lost 1 shard! 😢</p>"))

    if player["current_q"] < 10:
        cont_btn = widgets.Button(description="Next Question")
        cont_btn.on_click(lambda _: ask_question())
        display(cont_btn)
    else:
        end_miniquest()

def end_miniquest():
    era = eras[player["current_era"]]
    if player["current_score"] >= 7:
        player["shards"] += 2
        if era["name"] not in player["completed"]:
            player["completed"].append(era["name"])
        unlock_subjects()
        display(HTML(f"<h3 style='color:blue;'>Miniquest Complete!</h3><p>You scored {player['current_score']}/10 and earned 2 shards!</p>"))
    else:
        display(HTML(f"<h3 style='color:orange;'>Miniquest Failed</h3><p>You scored {player['current_score']}/10. Try again!</p>"))

    cont_btn = widgets.Button(description="Continue")
    cont_btn.on_click(lambda _: show_status())
    display(cont_btn)

def unlock_subjects():
    if player["shards"] >= 1 and "Literature" not in player["unlocked"]:
        player["unlocked"].append("Literature")
    if player["shards"] >= 2 and "Science" not in player["unlocked"]:
        player["unlocked"].append("Science")
    if player["shards"] >= 3 and "History" not in player["unlocked"]:
        player["unlocked"].append("History")

def open_shop():
    clear_output()
    display(HTML("<h3>Chrono Shard Shop</h3><p>Spend your shards on cool titles!</p>"))
    shop_items = [
        ("Time Traveler", 2),
        ("Puzzle Prince/Princess", 3),
        ("Riddle Master", 5)
    ]
    for title, cost in shop_items:
        btn = widgets.Button(description=f"{title} - {cost} shards")
        btn.on_click(lambda _, t=title, c=cost: buy_title(t, c))
        display(btn)

    back_btn = widgets.Button(description="Back")
    back_btn.on_click(lambda _: show_status())
    display(back_btn)

def buy_title(title, cost):
    clear_output()
    if player["shards"] >= cost:
        player["shards"] -= cost
        player["title"] = title
        display(HTML(f"<h3 style='color:green;'>Purchased!</h3><p>You are now <b>{title}</b>.</p>"))
    else:
        display(HTML("<h3 style='color:red;'>Not enough shards!</h3>"))
    back_btn = widgets.Button(description="Back to Shop")
    back_btn.on_click(lambda _: open_shop())
    display(back_btn)

def show_ultimate_award():
    display(HTML("""
    <div style='border:5px solid gold;padding:20px;text-align:center;background:linear-gradient(to right, gold, yellow);'>
        <h2 style='color:darkred;'>🏆 ULTIMATE AWARD: Chrono Master 🏆</h2>
        <p>You have mastered all eras and secured your place in the Chrono Hall of Fame!</p>
    </div>
    """))

# --- Name Input ---
name_box = widgets.Text(placeholder="Enter your name")
start_btn = widgets.Button(description="Start Game", button_style="success")
start_btn.on_click(start_game)
display(HTML("<h2>Welcome to ChronoQuest</h2><p>Enter your name to begin:</p>"))
display(name_box, start_btn)
