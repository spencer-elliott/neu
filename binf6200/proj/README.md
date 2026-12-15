# Final Project - Taxonomy Browser Application
# By Spencer Elliott
# BINF6200

Builds a full-stack web application that allows users to search and explore taxonomy data (similar to NCBI taxonomy). Starts by implementing a database using SQLModel (data provided in two provided taxonomy files), develops a RESTful API using FastAPI, and finally creates an interactive web interface using Dash.

How to run the project - terminal commands:
1. python3 database.py                      # Builds database.db from small_names.dmp and small_nodes.dmp.
2. uvicorn api:app --port 8080 --reload     # Starts the API. Run this in the same folder as database.db.
3. python3 dash_app.py                      # Starts the frontend. Open http://localhost:8050 to view the web app.
