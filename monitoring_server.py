from flask import Flask, jsonify, request            #flask-creates the web server  jsonify-converts python data into json http response    request- It allows your application to read information sent to it by another device or application.

app = Flask(__name__)                                #creates flask application

onts = {
        "ONT001": {
            "ont_id": "ONT001",
            "status": "online",
            "rx_level": -21.8
        },

        "ONT002": {
            "ont_id": "ONT002",
            "status": "online",
            "rx_level": -24.5
        },
        "ONT003":{
            "ont_id": "ONT003",
            "status": "offline",
            "rx_level": None
        }

    }


@app.route("/onts")                                   #a created route when someone enters "/onts"
def get_all_onts():                                   #gets all the ONTs
    return jsonify(onts)


@app.route("/ont/<ont_id>")
def get_single_ont(ont_id):                            #gets a ONT based on its id 

    if ont_id in onts:                                 #check if the ont id is one of the dictionaries keys
        return jsonify(onts.get(ont_id))               #only gets the specific ont information
    else:
        return jsonify({"error": "ONT not found"}), 404      #is an invalid request
    

@app.route("/ont/<ont_id>", methods=["PUT"])           #methods=["PUT"]-tells Flask this endpoint accepts PUT requests.
def update_ont(ont_id):

    data = request.get_json()                           #takes the json data and converts it to python

    if not data:
        return jsonify({"error": "Missing JSON data"}), 400 #the client sent an invalid or incomplete request
    
    if ont_id not in onts:                            
        return jsonify({"error": "ONT not found"}), 404  

    if "status" not in data or "rx_level" not in data:                      #validates that the must be a status and rx level
        return jsonify({"error": "Status and Rx level required"}), 400

    if data["status"] not in ["online", "offline"]:               #validates the input for ont status
        return jsonify({"error": "Invalid ONT status"}), 400

    if data["status"] == "offline" and data["rx_level"] is not None:                    #so that offline onts cant obtain a rx level
        return jsonify({"error": "Offline ONT can not have a RX measurement"}), 400

    if data["status"] == "online" and (not isinstance(data["rx_level"], (int, float)) or isinstance(data["rx_level"], bool)):        # so that online onts dont get a string or bool as a rx level 
        return jsonify({"error": "Online ONT must have a numeric Rx level"}), 400
    
    
    onts[ont_id]["status"] = data["status"]            #This takes the new status from the incoming JSON and updates the existing Python dictionary
    onts[ont_id]["rx_level"] = data["rx_level"]         #updates the rx_level from the incomung json
    
    return jsonify(onts[ont_id])

    
if __name__ == "__main__":        
    app.run(debug=True)                                 #app.run()-starts the flask web server    debug=True-enables automatic reloadingS