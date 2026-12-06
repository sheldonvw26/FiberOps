from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/ont")
def get_ont():
    ont_data = {

        "pop": "RWIP",
        "olt": "OLT05",
        "ont_id": "ONT001",
        "status": "online",
        "rx_level": -21.8,
        "before_rx": -29.5,
        "after_rx": -21.8

    }

    improvement = round(
        ont_data["after_rx"] - ont_data["before_rx"], 2
        )
    ont_data["improvement"] = improvement

    return jsonify(ont_data)

if __name__ == "__main__":
    app.run(debug=True)

