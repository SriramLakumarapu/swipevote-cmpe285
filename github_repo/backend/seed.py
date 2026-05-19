import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'votes.db')

conn = sqlite3.connect(DB_PATH)

conn.executescript('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        image_url TEXT NOT NULL,
        category TEXT
    );
    CREATE TABLE IF NOT EXISTS votes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT NOT NULL,
        item_id INTEGER NOT NULL,
        choice TEXT NOT NULL CHECK(choice IN ('yes','no')),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(session_id, item_id)
    );
''')

movies = [
    ("The Shawshank Redemption", "Two imprisoned men bond over years, finding solace and eventual redemption.", "https://image.tmdb.org/t/p/w500/lyQBXzOQSuE59IsHyhrp0qIiPAz.jpg", "Drama"),
    ("The Godfather", "The aging patriarch of an organized crime dynasty transfers control to his reluctant son.", "https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsLeleqKKo4bo.jpg", "Crime"),
    ("The Dark Knight", "Batman faces the Joker, a criminal mastermind who wants to plunge Gotham into anarchy.", "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg", "Action"),
    ("Pulp Fiction", "The lives of two mob hitmen, a boxer, and others intertwine in four tales of violence.", "https://image.tmdb.org/t/p/w500/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg", "Crime"),
    ("Forrest Gump", "Forrest Gump witnesses several historical events in 20th-century American history.", "https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg", "Drama"),
    ("Inception", "A thief who steals corporate secrets through dream-sharing technology is given a task.", "https://image.tmdb.org/t/p/w500/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg", "Sci-Fi"),
    ("The Matrix", "A computer hacker learns about the true nature of his reality and his role in its war.", "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg", "Sci-Fi"),
    ("Goodfellas", "The story of Henry Hill and his life in the mob, covering his time with the mob.", "https://image.tmdb.org/t/p/w500/aKuFiU82s5ISJpGZp7YkIr3kCUd.jpg", "Crime"),
    ("The Silence of the Lambs", "A young FBI cadet must receive the help of an incarcerated cannibal to catch another serial killer.", "https://image.tmdb.org/t/p/w500/rplLJ2hPcOQmkFhTqUte0MkEaO2.jpg", "Thriller"),
    ("Schindler's List", "In German-occupied Poland, industrialist Oskar Schindler saves Jews from the Holocaust.", "https://image.tmdb.org/t/p/w500/sF1U4EUQS8YHUYjNl3pMGNIQyr0.jpg", "Drama"),
    ("Interstellar", "A team of explorers travels through a wormhole in space to ensure humanity's survival.", "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg", "Sci-Fi"),
    ("Fight Club", "An insomniac office worker forms an underground fight club with a soap salesman.", "https://image.tmdb.org/t/p/w500/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg", "Drama"),
    ("The Lord of the Rings: Fellowship", "A meek Hobbit and companions set out on a journey to destroy the powerful One Ring.", "https://image.tmdb.org/t/p/w500/6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg", "Fantasy"),
    ("Star Wars: A New Hope", "Luke Skywalker joins forces with a Jedi Knight and rescues a princess.", "https://image.tmdb.org/t/p/w500/6FfCtAuVAW8XJjZ7eWeLibRLWTw.jpg", "Sci-Fi"),
    ("The Empire Strikes Back", "After the Rebels are overpowered by the Empire, Luke Skywalker begins his Jedi training.", "https://image.tmdb.org/t/p/w500/2l05cFWJacyIsTpsqSgH0wQXe4V.jpg", "Sci-Fi"),
    ("Gladiator", "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family.", "https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg", "Action"),
    ("The Lion King", "Lion prince Simba flees his kingdom after his father's murder and must reclaim his throne.", "https://image.tmdb.org/t/p/w500/sKCr78MXSLixwmZ8DyJLrpMsd15.jpg", "Animation"),
    ("Jurassic Park", "A pragmatic paleontologist visits a theme park of cloned dinosaurs on an island.", "https://image.tmdb.org/t/p/w500/oU7Oq2kFAAlGqbU4VoAE36g4hoI.jpg", "Sci-Fi"),
    ("Back to the Future", "Marty McFly is sent back in time to 1955 where he accidentally prevents his parents from meeting.", "https://image.tmdb.org/t/p/w500/fNOH9f1aA7XRTzl1sAOx9iF553Q.jpg", "Sci-Fi"),
    ("Titanic", "A love affair between a first-class socialite and a poor artist on the ill-fated voyage.", "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg", "Romance"),
    ("Avengers: Endgame", "The Avengers assemble once more to reverse Thanos's actions and restore balance to the universe.", "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg", "Action"),
    ("Parasite", "A poor family schemes to infiltrate a wealthy household in this Oscar-winning dark comedy.", "https://image.tmdb.org/t/p/w500/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg", "Thriller"),
    ("Spirited Away", "A girl wanders into a world ruled by gods, witches, and spirits while her parents are transformed.", "https://image.tmdb.org/t/p/w500/39wmItIWsg5sZMyRUHLkWBcuVCM.jpg", "Animation"),
    ("The Prestige", "Two magicians engage in a bitter rivalry that leads to dangerous obsession.", "https://image.tmdb.org/t/p/w500/bdN3gXuIZYaJP6s5KBPgowMfOQj.jpg", "Thriller"),
    ("Whiplash", "A promising young drummer enrolls at a music conservatory where he meets an abusive instructor.", "https://image.tmdb.org/t/p/w500/7fn624j5lj3xTme2SgiLCeuedmO.jpg", "Drama"),
    ("The Grand Budapest Hotel", "A legendary concierge and his young protégé become embroiled in theft and murder.", "https://image.tmdb.org/t/p/w500/eWdyYQreja6JGCzqHWXpWHDrrPo.jpg", "Comedy"),
    ("La La Land", "An aspiring actress and a jazz musician fall in love while pursuing their dreams in LA.", "https://image.tmdb.org/t/p/w500/uDO8zWDhfWwoFdKS4fzkUJt0Rf0.jpg", "Romance"),
    ("Mad Max: Fury Road", "In a post-apocalyptic wasteland, Max teams with a rebel warrior to flee a warlord.", "https://image.tmdb.org/t/p/w500/8tZYtuWezp8JbcsvHYO0O46tFbo.jpg", "Action"),
    ("The Revenant", "A frontiersman on a fur trading expedition fights for survival after being mauled by a bear.", "https://image.tmdb.org/t/p/w500/ji3ecJphATlVgZNY98spHfaHc4U.jpg", "Drama"),
    ("Blade Runner 2049", "A young blade runner unearths a long-buried secret that has the potential to plunge society into chaos.", "https://image.tmdb.org/t/p/w500/gajva2L0rPYkEWjzgFlBXCAVBE5.jpg", "Sci-Fi"),
    ("Get Out", "A Black man visits his white girlfriend's parents, only to discover a disturbing secret.", "https://image.tmdb.org/t/p/w500/tFXcEccSQMf3lfhfXKSU9iRBpa3.jpg", "Horror"),
    ("Hereditary", "A grieving family is haunted by dark mysteries after the death of their secretive grandmother.", "https://image.tmdb.org/t/p/w500/p9YMtPFJlFIBCnJz5URXF9IDiEn.jpg", "Horror"),
    ("1917", "Two British soldiers are sent on a dangerous mission to deliver a message that could save 1,600 lives.", "https://image.tmdb.org/t/p/w500/iZf0KyrE25z1sage4SYQLMzMsnp.jpg", "War"),
    ("Joker", "A failed comedian begins a downward spiral into madness that leads to a life of crime.", "https://image.tmdb.org/t/p/w500/udDclJoHjfjb8Ekgsd4FDteOkCU.jpg", "Drama"),
    ("Knives Out", "A detective investigates the death of the patriarch of an eccentric, combative family.", "https://image.tmdb.org/t/p/w500/pThyQovXQrws2vTOQL5oG7SCWDP.jpg", "Mystery"),
    ("Tenet", "A secret agent embarks on a dangerous mission through the world of international espionage.", "https://image.tmdb.org/t/p/w500/k68nPLbIST6NP96JmTxmZijZTr8.jpg", "Sci-Fi"),
    ("Dune", "A noble family becomes embroiled in a war for control over the galaxy's most valuable asset.", "https://image.tmdb.org/t/p/w500/d5NXSklpcvwN3Y1veneoxGNQScY.jpg", "Sci-Fi"),
    ("No Country for Old Men", "Violence and mayhem ensue after a hunter stumbles upon a drug deal gone wrong.", "https://image.tmdb.org/t/p/w500/stM0VSYC6GNqPgVcv5HFICFT1g8.jpg", "Thriller"),
    ("The Social Network", "The founding of Facebook leads to legal battles and a falling out among friends.", "https://image.tmdb.org/t/p/w500/n0ybibhJtQ5icDqTp8eRytcIHso.jpg", "Drama"),
    ("Django Unchained", "A freed slave teams with a bounty hunter to rescue his wife from a plantation.", "https://image.tmdb.org/t/p/w500/7oWY8VDWW7thTzWh3OKYRkWUlD5.jpg", "Western"),
    ("Inglourious Basterds", "In Nazi-occupied France, a plan by Jewish U.S. soldiers and a theater owner unfolds.", "https://image.tmdb.org/t/p/w500/7sfbEnaARXDDhKm0CZ7D7uc2sbo.jpg", "War"),
    ("The Wolf of Wall Street", "Based on the true story of Jordan Belfort, from his rise to a wealthy stock-broker.", "https://image.tmdb.org/t/p/w500/34m2tygAYBGqA9MXKhRDtzYd4Ld.jpg", "Drama"),
    ("Her", "A writer develops an unlikely relationship with an operating system designed to meet his every need.", "https://image.tmdb.org/t/p/w500/eCOtqtfvn7mxGCGuYAqMnRRFDIc.jpg", "Romance"),
    ("Gravity", "Two astronauts work together to survive after an accident leaves them adrift in space.", "https://image.tmdb.org/t/p/w500/uVsZBqTRjRuI8gb3mfFVZ9i9ZQNS.jpg", "Sci-Fi"),
    ("The Martian", "An astronaut becomes stranded on Mars after his team assumes him dead, and must survive.", "https://image.tmdb.org/t/p/w500/5BHuvQ6p9kfc091Z8RiFNhCwL4b.jpg", "Sci-Fi"),
    ("Gone Girl", "A man sees the spotlight shift when his wife disappears in a media circus.", "https://image.tmdb.org/t/p/w500/tXJSSlEe4oLmFWtiKEStf3eWuiJ.jpg", "Thriller"),
    ("Birdman", "A faded superhero actor attempts to revive his career by starring in a Broadway play.", "https://image.tmdb.org/t/p/w500/nFNBTi7SvdDo66OCMTBIBF1G3qE.jpg", "Drama"),
    ("The Hateful Eight", "In post-Civil War Wyoming, bounty hunters converge at a stagecoach waystation.", "https://image.tmdb.org/t/p/w500/tPkPR04DZHF4fKx9lOi45OtxEgN.jpg", "Western"),
    ("Ex Machina", "A programmer is invited to evaluate an AI robot with human-like consciousness.", "https://image.tmdb.org/t/p/w500/btPlH9nMDHfW85XnvIHHZoHGCeF.jpg", "Sci-Fi"),
    ("Room", "A woman and her young son escape from years of captivity and must adapt to the outside world.", "https://image.tmdb.org/t/p/w500/b96hquQFTPZSwDJjOW71aR3dIKU.jpg", "Drama"),
    ("Moonlight", "A young black man grapples with his identity and sexuality across three chapters of his life.", "https://image.tmdb.org/t/p/w500/4911T5FbJ9eAlnL983QVRBqpBEQ.jpg", "Drama"),
    ("Black Swan", "A ballet dancer wins the lead in Swan Lake but slowly loses her sanity.", "https://image.tmdb.org/t/p/w500/b35mhbCjJoLhdsWNFVG9FoEWwXk.jpg", "Thriller"),
    ("Arrival", "A linguist works with the military to communicate with alien lifeforms after they land on Earth.", "https://image.tmdb.org/t/p/w500/x2FJsf1ElAgr63Y3PNPtJrcmpoe.jpg", "Sci-Fi"),
    ("Everything Everywhere All at Once", "A middle-aged Chinese immigrant is swept up in an adventure where she alone can save the multiverse.", "https://image.tmdb.org/t/p/w500/w3LxiVYdWWRvEVdn5RYq6jIqkb1.jpg", "Sci-Fi"),
    ("Top Gun: Maverick", "After more than thirty years, Maverick is still pushing the envelope as a top naval aviator.", "https://image.tmdb.org/t/p/w500/62HCnUTziyWcpDabo8diEwYB2LV.jpg", "Action"),
    ("The Batman", "Batman ventures into Gotham City's underworld when a sadistic killer leaves behind cryptic clues.", "https://image.tmdb.org/t/p/w500/74xTEgt7R36Fpooo50r9T25onhq.jpg", "Action"),
    ("Oppenheimer", "The story of J. Robert Oppenheimer's role in the development of the atomic bomb.", "https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg", "Drama"),
    ("Barbie", "Barbie and Ken go on a journey of self-discovery after leaving Barbieland.", "https://image.tmdb.org/t/p/w500/iuFNMS8vlbMGNyg1q8ZtEuPBmgB.jpg", "Comedy"),
    ("Spider-Man: Into the Spider-Verse", "Teen Miles Morales becomes Spider-Man and crosses paths with alternate versions of the hero.", "https://image.tmdb.org/t/p/w500/iiZZdoQBEYBv6id8su7ImL0oCbD.jpg", "Animation"),
    ("Coco", "A young boy who aspires to be a musician is magically transported to the Land of the Dead.", "https://image.tmdb.org/t/p/w500/gGEsBPAijhVUFoiNpgZXqRVWJt2.jpg", "Animation"),
    ("Soul", "A musician who has lost his passion for music is transported out of his body and must find his way back.", "https://image.tmdb.org/t/p/w500/hm58Jw4Lw8OIeECIq5qyPYhAeRJ.jpg", "Animation"),
    ("The Truman Show", "An insurance salesman discovers his whole life is actually a reality TV show.", "https://image.tmdb.org/t/p/w500/vuza0WqY239yBXOadKlGwJsZJFE.jpg", "Drama"),
    ("American Beauty", "A middle-aged father experiences a life-changing obsession with a high school girl.", "https://image.tmdb.org/t/p/w500/wby9315QzAL4j36KOpWkPNMuBao.jpg", "Drama"),
    ("A Beautiful Mind", "A troubled mathematician accepts a mysterious assignment that leads him into a conspiracy.", "https://image.tmdb.org/t/p/w500/2WXopuuuopDMRBCJHMJD4nbfAUL.jpg", "Drama"),
    ("Catch Me If You Can", "A teenager cons people by posing as Pan Am pilot, a doctor, and a legal prosecutor.", "https://image.tmdb.org/t/p/w500/uYqewGRFpePb3zJHEONPqiYBOjH.jpg", "Crime"),
    ("The Departed", "An undercover cop and a mole in the police attempt to identify each other while working for a gang.", "https://image.tmdb.org/t/p/w500/nT97ifVT2J1yMQmeq20Qblg61T.jpg", "Crime"),
    ("Casino Royale", "James Bond's first mission as 007 takes him to a poker game in Montenegro.", "https://image.tmdb.org/t/p/w500/34DF0VHMsRgC6gYvBQNyiZUEKOA.jpg", "Action"),
    ("Children of Men", "In a world without hope, a civil servant must escort a miraculous pregnant woman to safety.", "https://image.tmdb.org/t/p/w500/5WndSMnRwMHeFMCnLObjEMXkFgN.jpg", "Sci-Fi"),
    ("Pan's Labyrinth", "In post-WWII Spain, a girl discovers a fantasy world while her stepfather hunts rebels.", "https://image.tmdb.org/t/p/w500/htM7As1mNOoX8LLlDhv9OOGWQtG.jpg", "Fantasy"),
    ("District 9", "An extraterrestrial race forced to live in slums finds a kindred spirit in a government agent.", "https://image.tmdb.org/t/p/w500/tuFaWiqX0TXoXDiEgSBSKFHgUPY.jpg", "Sci-Fi"),
    ("Moon", "An astronaut nearing the end of his three-year stint on the Moon begins to question everything.", "https://image.tmdb.org/t/p/w500/oWJF9hMfp3YlsYjrCiWdTNYTuUq.jpg", "Sci-Fi"),
    ("Drive", "A Hollywood stuntman moonlights as a getaway driver and falls for his neighbor.", "https://image.tmdb.org/t/p/w500/602vevIURmpzkMPtIEoGcG6AJZW.jpg", "Crime"),
    ("Prisoners", "When his daughter goes missing, a desperate father takes matters into his own hands.", "https://image.tmdb.org/t/p/w500/iLBdEEyKAVxFZUggFyoGm7jdj89.jpg", "Thriller"),
    ("Zodiac", "A cartoonist and a reporter become obsessed with the Zodiac killings in San Francisco.", "https://image.tmdb.org/t/p/w500/qvCvQGnIYrjxnuPCEYrFxQFaUr9.jpg", "Mystery"),
    ("There Will Be Blood", "A determined prospector begins a ruthless rise to power during California's early oil boom.", "https://image.tmdb.org/t/p/w500/fa0RDkAlCec0STeMNAhPaF89q6U.jpg", "Drama"),
    ("The Pianist", "A Polish musician struggles to survive the destruction of the Warsaw ghetto of WWII.", "https://image.tmdb.org/t/p/w500/2hFvxCCWrTmCYwfy7yum0GKRi3Y.jpg", "Drama"),
    ("City of God", "In the slums of Rio de Janeiro in the 1970s, two boys diverge in their fates.", "https://image.tmdb.org/t/p/w500/k7eYdWvhYQyRQoU2TB2A2Xu2grZ.jpg", "Crime"),
    ("Amelie", "A shy waitress decides to change the lives of those around her for the better.", "https://image.tmdb.org/t/p/w500/iWkPSMO0tlCRbmcnqrRhLvDIGhj.jpg", "Romance"),
    ("Oldboy", "After being kidnapped and imprisoned for fifteen years, a man seeks his captor.", "https://image.tmdb.org/t/p/w500/pWDtjs568ZfOTMbURQBYuT4Qxka.jpg", "Thriller"),
    ("Crouching Tiger Hidden Dragon", "Two warriors pursue a mysterious young noblewoman who has stolen a sword in imperial China.", "https://image.tmdb.org/t/p/w500/eKoL42AEFzqCEBi1YNONGXq3p7M.jpg", "Action"),
    ("Life of Pi", "A young man who survives a disaster at sea is hurtled into an epic journey with a Bengal tiger.", "https://image.tmdb.org/t/p/w500/t4aXJ0MXMvgYpXGGlFOoMExMQUL.jpg", "Drama"),
    ("Black Panther", "T'Challa returns home as king of Wakanda but finds his sovereignty challenged.", "https://image.tmdb.org/t/p/w500/uxzzxijgPIY7slzFvMotPv8wjKA.jpg", "Action"),
    ("Avengers: Infinity War", "The Avengers and allies must be willing to sacrifice all to defeat Thanos.", "https://image.tmdb.org/t/p/w500/7WsyChQLEftFiDOVTGkv3hFpyyt.jpg", "Action"),
    ("Thor: Ragnarok", "Imprisoned on Sakaar, Thor must race against time to return to Asgard and stop Ragnarok.", "https://image.tmdb.org/t/p/w500/rzRwTcFvttcN1ZpX2xv4j3tSdJu.jpg", "Action"),
    ("Guardians of the Galaxy", "A group of intergalactic criminals must pull together to stop a fanatical warrior.", "https://image.tmdb.org/t/p/w500/r7vmZjiyZw9rpJMQJdXpjgiCOk9.jpg", "Action"),
    ("Logan", "In 2029, a weary Logan cares for an ailing Professor X and must protect a young mutant girl.", "https://image.tmdb.org/t/p/w500/fnbjcRDYn6YviCcePDnGdyAkYsB.jpg", "Action"),
    ("Deadpool", "A former Special Forces operative turned mercenary gains accelerated healing powers.", "https://image.tmdb.org/t/p/w500/fSRb7vyIP8rQpL05zELWjKhMLgi.jpg", "Action"),
    ("Wonder Woman", "Diana, an Amazonian warrior, leaves home to fight a war she must stop.", "https://image.tmdb.org/t/p/w500/gfJGlDaHuWimErCr5Ql0I8x9QSy.jpg", "Action"),
    ("Doctor Strange", "A former neurosurgeon is drawn into a world of the mystic arts.", "https://image.tmdb.org/t/p/w500/xfWac8MTYDxujaxgPVcRD0pVs5X.jpg", "Action"),
    ("Shutter Island", "US Marshal Teddy Daniels investigates the disappearance of a murderer from a hospital for the criminally insane.", "https://image.tmdb.org/t/p/w500/kfczDvzNWHcRFHCXfioiQ0Vod4a.jpg", "Thriller"),
    ("Memento", "A man with short-term memory loss attempts to track down his wife's murderer.", "https://image.tmdb.org/t/p/w500/yuNs09hvpHVU1cXnO8o4rteiAfZ.jpg", "Mystery"),
    ("American History X", "A former neo-nazi skinhead tries to prevent his younger brother from going down the same wrong path.", "https://image.tmdb.org/t/p/w500/sKnE8HTOG77E8sOrBg1o3TSLI86.jpg", "Drama"),
    ("Requiem for a Dream", "The drug-induced utopias of four Coney Island people are shattered when their addictions run deep.", "https://image.tmdb.org/t/p/w500/nOd6vjEmzCT0k4VYqsA2hwyi87C.jpg", "Drama"),
    ("Eternal Sunshine of the Spotless Mind", "A couple undergoes a medical procedure to have each other erased from their memories.", "https://image.tmdb.org/t/p/w500/5MwkWH9tYHv3mV9OiF0wMaxSSbq.jpg", "Romance"),
    ("Lost in Translation", "An aging American movie star and a neglected young woman form an unlikely bond in Tokyo.", "https://image.tmdb.org/t/p/w500/6Puc2mOgvVjJHPYNJZ4Hq0HqOlz.jpg", "Drama"),
    ("Kill Bill Vol. 1", "After awakening from a coma, a woman seeks revenge on the assassins who tried to kill her.", "https://image.tmdb.org/t/p/w500/v7TaX8kXMXs5yFFGR41guUDNcnB.jpg", "Action"),
    ("Se7en", "Two detectives chase a serial killer who uses the seven deadly sins as motives.", "https://image.tmdb.org/t/p/w500/69Sns8WoET6CfaYlIkHbla4l7nC.jpg", "Thriller"),
    ("The Usual Suspects", "A con man in police custody tells the story of a heist gone wrong and a mysterious criminal.", "https://image.tmdb.org/t/p/w500/bUVtdKa9t5R7XBg4ro14aI5pGGo.jpg", "Mystery"),
    ("Heat", "A group of professional bank robbers start to feel the heat from police.", "https://image.tmdb.org/t/p/w500/zMyfPUelumio3tiDKPffaUpsQTD.jpg", "Crime"),
    ("12 Angry Men", "A jury holdout attempts to prevent a miscarriage of justice by forcing his colleagues to reconsider.", "https://image.tmdb.org/t/p/w500/ppd84D2i9W8jNBGDDKRp6X6GEKm.jpg", "Drama"),
    ("The Green Mile", "The lives of guards on Death Row are affected by a gentle giant inmate with a mysterious gift.", "https://image.tmdb.org/t/p/w500/velWPhVMQeQKcxggNEU8YmU1K8.jpg", "Drama"),
]

conn.execute('DELETE FROM items')
conn.execute("DELETE FROM sqlite_sequence WHERE name='items'")
conn.executemany(
    'INSERT INTO items (title, description, image_url, category) VALUES (?, ?, ?, ?)',
    movies
)
conn.commit()
conn.close()
print(f"✅ Seeded {len(movies)} movies into the database.")
