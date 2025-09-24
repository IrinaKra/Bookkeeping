import main


def test_view_initializes_map_when_no_init(client):
    # no /init get 2x2 — initialize map/size
    payload = {
        "map": [
            [{"type": "PLAINS", "agent": None}, {"type": "OCEAN", "agent": None}],
            [{"type": "MOUNTAIN", "agent": None}, None],
        ]
    }
    r = client.post("/agent/1/view", json=payload)
    assert r.status_code == 200

    assert main.CONTEXT["size"] == 2
    assert main.CONTEXT["map"][0][0]["type"] == "PLAINS"
    assert main.CONTEXT["map"][0][1]["type"] == "OCEAN"
    assert main.CONTEXT["map"][1][0]["type"] == "MOUNTAIN"
    # None should not update the existing data
    assert main.CONTEXT["map"][1][1] is None


def test_view_merge_preserves_known_and_adds_new(client):
    # initialize 3x3
    client.post("/init", json={"map_size": 3, "init_balance": 300, "team": "RED"})

    # fix step: (0,0)=OCEAN
    m1 = [
        [{"type": "OCEAN"}, None, None],
        [None, None, None],
        [None, None, None],
    ]
    assert client.post("/agent/1/view", json={"map": m1}).status_code == 200
    assert main.CONTEXT["map"][0][0]["type"] == "OCEAN"
    assert main.CONTEXT["map"][0][1] is None

    # second step: (0,0)=None (not updated), (0,1)=PLAINS
    m2 = [
        [None, {"type": "PLAINS"}, None],
        [None, None, None],
        [None, None, None],
    ]
    assert client.post("/agent/1/view", json={"map": m2}).status_code == 200
    assert main.CONTEXT["map"][0][0]["type"] == "OCEAN"   # сохранилось
    assert main.CONTEXT["map"][0][1]["type"] == "PLAINS"  # добавилось


def test_view_handles_partial_rows_without_index_error(client):
    # map 3x3
    client.post("/init", json={"map_size": 3, "init_balance": 300, "team": "RED"})

    # idetify cell and None does not clean it
    main.CONTEXT["map"][2][2] = {"type": "PLAINS"}

    partial = [
        [{"type": "DESERT"}],  # only [0,0]
        [None, {"type": "OCEAN"}],  # [1,0]=None (ignore), [1,1]=OCEAN
    ]
    r = client.post("/agent/1/view", json={"map": partial})
    assert r.status_code == 200

    assert main.CONTEXT["map"][0][0]["type"] == "DESERT"
    assert main.CONTEXT["map"][1][1]["type"] == "OCEAN"
    # the previouse data exists
    assert main.CONTEXT["map"][2][2]["type"] == "PLAINS"


def test_view_ignores_cells_out_of_context_size(client):
    # size=2
    client.post("/init", json={"map_size": 2, "init_balance": 300, "team": "RED"})
    bigger = [
        [{"type": "PLAINS"}, {"type": "PLAINS"}, {"type": "OCEAN"}],
        [{"type": "MOUNTAIN"}, {"type": "DESERT"}, {"type": "PLAINS"}],
        [{"type": "OCEAN"}, {"type": "PLAINS"}, {"type": "PLAINS"}],
    ]
    r = client.post("/agent/1/view", json={"map": bigger})
    assert r.status_code == 200

    assert main.CONTEXT["map"][0][0]["type"] == "PLAINS"
    assert main.CONTEXT["map"][0][1]["type"] == "PLAINS"
    assert main.CONTEXT["map"][1][0]["type"] == "MOUNTAIN"
    assert main.CONTEXT["map"][1][1]["type"] == "DESERT"


def test_view_ignores_request_without_map_field(client):
    # with /init the map is identified
    client.post("/init", json={"map_size": 2, "init_balance": 300, "team": "RED"})
    before = [row[:] for row in main.CONTEXT["map"]]

    r = client.post("/agent/1/view", json={"not_map": []})
    assert r.status_code == 200
    # the map is not changed
    assert main.CONTEXT["map"] == before
