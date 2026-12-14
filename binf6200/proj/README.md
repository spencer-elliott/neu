# README (in progress)

HOW TO RUN THIS:

python database.py                      # once, builds database.db
uvicorn api:app --port 8080 --reload    # in the same folder as database.db
python dash_app.py                      # open http://localhost:8050

