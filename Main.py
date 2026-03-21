from scr.database import SongDatabase
from scr.regocnize import record_and_recognize

db = SongDatabase()
db.index_directory("songs/")

while True:
    input("press enter to start recognizing...")
    best_name, best_score, all_scores = record_and_recognize(db)

    print(f"Match: {best_name} (score: {best_score})")
    print(f"Hash table States: {db.table.stats()}")