from flask import Flask, jsonify

app = Flask(__name__)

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


@app.route("/onts")
def get_all_onts():       #gets all the ONTs
    return jsonify(onts)

@app.route("/ont/<ont_id>")
def get_single_ont(ont_id):      #gets a ONT based on its id 

    if ont_id in onts:                   #check if the ont id is one of the dictionaries keys
        return jsonify(onts.get(ont_id))
    else:
        return jsonify({"ERROR!!!": "ONT not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)