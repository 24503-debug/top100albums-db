import sqlite3

#contants and variables 
database = "albums.db"

#function
def print_all_albums():
    db = sqlite3.connect(database)
    cursor = db.cursor()
    sql = "SELECT * FROM apple_top_100 ORDER by ranking ASC"
    cursor.execute(sql)
    result = cursor.fetchall()
    
    print(f"{'Rank':<6}{'Album Name':<45}{'Artist':<35}{'Genre':<25}{'Year':<6}")
    for album in result:
        print(f"{album[0]:<6}{album[1]:<45}{album[2]:<35}{album[3]:<25}{album[4]:<6}")
    db.close()

def print_all_albums_by_name():
    db = sqlite3.connect(database)
    cursor = db.cursor()
    sql = "SELECT * FROM apple_top_100 ORDER by album_name ASC"
    cursor.execute(sql)
    result = cursor.fetchall()
    
    print(f"{'Rank':<6}{'Album Name':<45}{'Artist':<35}{'Genre':<25}{'Year':<6}")
    for album in result:
        print(f"{album[0]:<6}{album[1]:<45}{album[2]:<35}{album[3]:<25}{album[4]:<6}")
    db.close()

def print_all_albums_by_artist():
    db = sqlite3.connect(database)
    cursor = db.cursor()
    sql = "SELECT * FROM apple_top_100 ORDER by artist ASC"
    cursor.execute(sql)
    result = cursor.fetchall()
    
    print(f"{'Rank':<6}{'Album Name':<45}{'Artist':<35}{'Genre':<25}{'Year':<6}")
    for album in result:
        print(f"{album[0]:<6}{album[1]:<45}{album[2]:<35}{album[3]:<25}{album[4]:<6}")
    db.close()

def print_all_albums_by_genre():
    db = sqlite3.connect(database)
    cursor = db.cursor()
    sql = "SELECT * FROM apple_top_100 ORDER by genre ASC"
    cursor.execute(sql)
    result = cursor.fetchall()
    
    print(f"{'Rank':<6}{'Album Name':<45}{'Artist':<35}{'Genre':<25}{'Year':<6}")
    for album in result:
        print(f"{album[0]:<6}{album[1]:<45}{album[2]:<35}{album[3]:<25}{album[4]:<6}")
    db.close()
    
def print_all_albums_by_year():
    db = sqlite3.connect(database)
    cursor = db.cursor()
    sql = "SELECT * FROM apple_top_100 ORDER by year ASC"
    cursor.execute(sql)
    result = cursor.fetchall()
    
    print(f"{'Rank':<6}{'Album Name':<45}{'Artist':<35}{'Genre':<25}{'Year':<6}")
    for album in result:
        print(f"{album[0]:<6}{album[1]:<45}{album[2]:<35}{album[3]:<25}{album[4]:<6}")
    db.close()

