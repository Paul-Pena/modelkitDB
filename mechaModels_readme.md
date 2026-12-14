# Author: Paul Pena

#
# Automatic Docker Mongo install for modelkits database
#

# Open an ide of your choice that supports python and open the terminal in the ide,
# (Recommended: Microsoft Visual Studio Code)
# Or Open a terminal inside of this folder. 

# Run pip install pymongo in the terminal to enable mongodb libraries for python
# macOS and Linux:
python3 -m pip install pymongo
# Windows
python -m pip install pymongo

# Run the createDatabase.py script in your ide to create the modelkits 
# and copy data from mecha.json
createDatabase.py

# Optional: Run the createDatabase.py script in your terminal
# macOS and Linux:
python3 createDatabase.py
# Windows
python createDatabase.py

# Run the mechaModels.py script in your ide to use 7 quires that will
# interact with the modelkits database. 
mechaModels.py

# Optional: Run the mechaModels.py script in your terminal
# macOS and Linux:
python3 mechaModels.py
# Windows
python mechaModels.py

#
# Manual Docker Mongo install for modelkits database
#

# Open a terminal inside of this folder. 

# Start the mongodb cluster
docker compose -f docker-compose-mecha-mongo.yaml up -d

# Copy mecha JSON file into the container
docker cp mecha.json mecha_mongo:/tmp/mecha.json

# Connect to mongo container
docker exec -it mecha_mongo bash

# Import the JSON file into a mongodb database
mongoimport --port 27017 --authenticationDatabase "admin" -u "root" --db mecha --collection modelkits --file /tmp/mecha.json

# Use this password when prompted
password: M0d3l$ar3co0!

# Connect to Mongo DB via the CLI
# Use the password above
mongosh --port 27017 --authenticationDatabase "admin" -u "root" -p

# check for a database named mecha
show dbs;

# Connect to the mecha database
use mecha;

# Check if the modelkits collection exists
show collections;

# Exit to the container or open this folder inside an ide that supports python

# Run pip install pymongo in the terminal to enable mongodb libraries for python
pip install pymongo

# Run the mechaModels.py script in your ide to use 7 quires that will
# interact with the modelkits database. 
mechaModels.py

# Optional: Run the mechaModels.py script in your terminal
# macOS and Linux:
python3 mechaModels.py
# Windows
python mechaModels.py

# 
# Connect to the database using MongoDB compass
#

# Use the following steps if you want to use the MongoDB compass GUI
# download MongoDB Compas from this url: 
https://www.mongodb.com/try/download/compass

# run the downloaded installer. 

# open MongoDB Compass

# In the connections tab press the + icon to crate a new connection.

# In the local host window replace the connection string with the one below:
mongodb://root:M0d3l%24ar3co0!@localhost:27017/?authSource=admin

# Click the save and connect button

#
# Perform the following steps only if you want to delete the database
# and restart from scratch
#

# Open a terminal inside of this folder

# Stop mecha_mongo node
docker stop mecha_mongo

# Remove mecha_mongo node
docker rm mecha_mongo

# Remove orphan volumes
docker volume prune

# Run docker compose down
docker compose -f docker-compose-mecha-mongo.yaml down -v
