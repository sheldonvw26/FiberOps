

import sqlite3                                       #sqlite- learning database
from flask import Flask, jsonify, request            #flask-creates the web server  jsonify-converts python data into json http response    request- It allows your application to read information sent to it by another device or application.


app = Flask(__name__)                                #creates flask application

def get_db_connection():                                     #have to use functon for thread reading error
    connection = sqlite3.connect("fibreops.db")           #creates the db file named "fibreops.db" and a connection to the db
    return connection

connection = get_db_connection()
cursor = connection.cursor()                          #A cursor allows Python to execute SQL commands against the database

cursor.execute("""
    CREATE TABLE IF NOT EXISTS onts(                      
    ont_id TEXT PRIMARY KEY,
    status TEXT NOT NULL,
    rx_level REAL
    )
""")
#CREATE TABLE -creates a database table
#IF NOT EXISTS- prevents an error if the table already exists
#ont_id TEXT PRIMARY KEY- makes every ONT identifier unique
#status TEXT NOT NULL- requires a status
#rx_level REAL- stores decimal measurements and permits NULL

connection.commit()                                     #saves changes to the db

cursor.execute(                                                                     
    "INSERT OR IGNORE INTO onts (ont_id, status, rx_level) VALUES (?, ?, ?)",                       
    ("ONT001", "online", -21.8)
)

cursor.execute(
    "INSERT OR IGNORE INTo onts (ont_id, status, rx_level) VALUES (?, ?, ?)",
    ("ONT002", "online", -24.5 )
)
cursor.execute(
    "INSERT OR IGNORE INTO onts (ont_id, status, rx_level) VALUES (?, ?, ?)",
    ("ONT003", "offline", None)
)
#INSERT INTO onts — adds a record to the ONT table.
#(ont_id, status, rx_level) — specifies which columns receive data.
#VALUES (?, ?, ?) — creates three placeholders.
#("ONT001", "online", -21.8) — supplies the actual values.
#OR IGNORE — prevents duplicate ONT IDs from causing an error if you run the script again.

#SELECT retrieves existing records without changing them.
#UPDATE modifies existing records in the database.
#INSERT adds new records.
#DELETE removes records.

#1. UPDATE onts — identifies the table.
#2. SET status = ?, rx_level = ? — specifies which values must change.
#3. WHERE ont_id = ? — identifies which ONT to update.
#Important: Without the WHERE condition, you could accidentally update every ONT in the database.




connection.commit()
connection.close()                                    #have to close connection


#cursor.execute("SELECT * FROM onts WHERE ont_id = ?", ("ONT001", )) 
#SELECT = retrieve data.
#* = all columns.
#FROM onts = from the ONT table.

#rows = cursor.fetchall()                                #It retrieves all the records returned by SELECT query and stores them in a Python variable called rows
#row = cursor.fetchone()                                          # returnes as a tuple (a set list canot be edited or changed )
#if row is None:
#    print("ont not found")
#else:
 #   print(f'ont id:{row[0]}')
 #   print(f'rx levels:{row[2]}')

@app.route("/onts")
def get_all_onts():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM onts")
    rows = cursor.fetchall()

    connection.close()

    return jsonify(rows)


@app.route("/ont/<ont_id>")
def get_single_ont(ont_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM onts WHERE ont_id = ?", (ont_id,))
    row = cursor.fetchone()
    
    connection.close()
    if row is  None :
        return jsonify({"error": "ONT not found"}), 404
    else:
        return jsonify(row)



@app.route("/ont/<ont_id>", methods=["PUT"])
def update_ont(ont_id):

    data = request.get_json()
    if not data:
        return jsonify({"error": "missing JSON data"}), 400

    
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE onts SET status = ?,rx_level = ? WHERE ont_id = ? ",
        (data["status"], data["rx_level"], ont_id) 
    )

    updated_rows =cursor.rowcount
    print(updated_rows)

    connection.commit()
    connection.close()
    if updated_rows == 0:
        return jsonify({"error":"ONT not found"}), 404
    else:
        return jsonify({"updated": "update successful"})
    














#@app.route("/ont/<ont_id>", methods=["PUT"])           #methods=["PUT"]-tells Flask this endpoint accepts PUT requests. must be string
#def update_ont(ont_id):

    #data = request.get_json()                           #takes the json data and converts it to python

    #if not data:
        #return jsonify({"error": "Missing JSON data"}), 400 #the client sent an invalid or incomplete request
    
    #if ont_id not in onts:                            
        #return jsonify({"error": "ONT not found"}), 404  

    #if "status" not in data or "rx_level" not in data:                      #validates that the must be a status and rx level
        #return jsonify({"error": "Status and Rx level required"}), 400

    #if data["status"] not in ["online", "offline"]:               #validates the input for ont status
       # return jsonify({"error": "Invalid ONT status"}), 400

    #if data["status"] == "offline" and data["rx_level"] is not None:                    #so that offline onts cant obtain a rx level
        #return jsonify({"error": "Offline ONT can not have a RX measurement"}), 400

    #if data["status"] == "online" and (not isinstance(data["rx_level"], (int, float)) or isinstance(data["rx_level"], bool)):        # so that online onts dont get a string or bool as a rx level 
        #return jsonify({"error": "Online ONT must have a numeric Rx level"}), 400
    
    
    #onts[ont_id]["status"] = data["status"]            #This takes the new status from the incoming JSON and updates the existing Python dictionary
    #onts[ont_id]["rx_level"] = data["rx_level"]         #updates the rx_level from the incomung json

    #return jsonify(onts[ont_id])

    
if __name__ == "__main__":        
    app.run(debug=True)                                 #app.run()-starts the flask web server    debug=True-enables automatic reloadingS