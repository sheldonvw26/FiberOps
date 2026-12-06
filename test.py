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

selected_ont = onts["ONT002"]["rx_level"]
print(selected_ont)