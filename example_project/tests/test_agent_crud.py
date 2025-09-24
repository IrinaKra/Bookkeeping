import main


def test_agent_post_creates_in_db(client):
    # create an agent (example from documentation: POWER_PLANT)
    payload = {
        "type": "POWER_PLANT",
        "location": [10, 4],
        "power_type": "SOLAR_PANELS",
    }
    r = client.post("/agent/1", json=payload)
    assert r.status_code == 200

    # there is one record
    assert 1 in main.DB
    assert main.DB[1]["type"] == "POWER_PLANT"
    assert main.DB[1]["location"] == [10, 4]
    assert main.DB[1].get("power_type") == "SOLAR_PANELS"


def test_agent_patch_updates_existing(client):
    # create an engineer
    client.post("/agent/2", json={"type": "ENGINEER_BOT", "location": [0, 0]})

    # get success
    patch = {"location": [10, 4], "warehouse": {"WINDMILL": 1}}
    r = client.patch("/agent/2", json=patch)
    assert r.status_code == 200

    # the fields are updated
    assert main.DB[2]["location"] == [10, 4]
    assert main.DB[2]["warehouse"] == {"WINDMILL": 1}


def test_agent_delete_removes(client):
    # create and delete
    client.post("/agent/3", json={"type": "ENGINEER_BOT", "location": [1, 1]})
    r = client.delete("/agent/3")
    assert r.status_code == 200
    assert 3 not in main.DB
