from pyscript import document

memories = [
    ("2.png", "Grade 9 Teen Talk 2025", "A fun and meaningful day filled with lessons, laughter, and self-discovery! Best day ever!!!!"),
    ("9.jpg", "Grade 9 Trash to Trees", "One of the happiest moments as we helped the environment through recycling activities together!"),
    ("1.jpg", "Outreach Program, Sitio Burog", "A heartwarming experience of giving back and spreading happiness to the community. The kids were so cute <3333"),
    ("hallo.jpg", "Halloween 2026", "Definitely one of the most exciting days with costumes, fun themes, and unforgettable memories! So fun to be an emcee!! Golden OBMC Honmoon!"),
    ("5.webp", "UP Aguman Pautakan", "A challenging but fulfilling competition that tested our teamwork and knowledge."),
    ("4.png", "Food Fair Mini Mart", "A fun-filled event where we learned business skills while enjoying delicious food together! Most productive day for 10E and Ms. Franco :P"),
    ("7.jpg", "Grade 10 and 6 Joint Camp Out", "An unforgettable bonding experience full of teamwork, games, and laughter. Enjoyed so much!"),
    ("6.png", "Ped Xing XVII", "An inspiring event that helped us become more aware and socially involved. Learned so much!"),
    ("8.JPG", "Ateneo 16th Model United Nations", "A memorable experience discussing global issues and representing different countries. One big fight :DDD"),
    ("10.png", "Grade 10 Peace Congress", "A meaningful event that promoted unity, leadership, and peace among students. Team Tune Kapampangan <3"),
    ("11.JPEG", "High School Intramurals", "One of the best and most energetic events filled with sports, teamwork, and school spirit! Overall Champion!! Will miss Green Hornets!"),
    ("12.png", "President's Day", "A proud and emotional celebration of leadership, achievements, and our CAT journey. Last hurrah for Grade 10 :(")
    ]

gallery = document.getElementById("gallery")

for img, title, desc in memories:
    card = f"""
    <div class="col-demo">
        <img src="{img}" class="img-fluid">
        <h5>{title}</h5>
        <h3>{desc}</h3>
    </div>
    """
    gallery.innerHTML += card