import main

# FACTORY


def test_factory_builds_bot_when_engineers_lt_2(client, monkeypatch):
    # create FACTORY
    client.post('/agent/1', json={'type': 'FACTORY', 'warehouse': {}})

    # detemine a position
    monkeypatch.setattr(main.random, 'choice', lambda seq: seq[0])

    resp = client.get('/agent/1/action')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['type'] == 'BUILD_BOT'
    assert isinstance(data['params']['d_loc'], list)
    assert tuple(data['params']['d_loc']) in {(-1, -1), (-1, 1), (1, -1), (1, 1)}


def test_factory_assembles_when_engineers_ge_2_and_warehouse_lt_3(client):
    # empty FACTORY
    client.post('/agent/1', json={'type': 'FACTORY', 'warehouse': {}})
    # two engineers
    client.post('/agent/2', json={'type': 'ENGINEER_BOT', 'location': [0, 0]})
    client.post('/agent/3', json={'type': 'ENGINEER_BOT', 'location': [0, 1]})

    resp = client.get('/agent/1/action')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['type'] == 'ASSEMBLE_POWER_PLANT'
    assert data['params']['power_type'] == 'WINDMILL'


def test_factory_none_when_warehouse_full(client):
    # engineers >= 3 -> do nothing
    client.post('/agent/1', json={'type': 'FACTORY', 'warehouse': {'WINDMILL': 3}})
    client.post('/agent/2', json={'type': 'ENGINEER_BOT', 'location': [0, 0]})
    client.post('/agent/3', json={'type': 'ENGINEER_BOT', 'location': [0, 1]})

    resp = client.get('/agent/1/action')
    assert resp.status_code == 200
    assert resp.get_json() == {'type': 'NONE', 'params': {}}

# ENGINEER


def test_engineer_explore_when_tile_unknown(client):
    # no map -> tile=None -> EXPLORE
    client.post('/agent/7', json={'type': 'ENGINEER_BOT', 'location': [1, 1]})
    resp = client.get('/agent/7/action')
    assert resp.status_code == 200
    assert resp.get_json()['type'] == 'EXPLORE'


def test_engineer_deploy_on_ocean(client, monkeypatch):
    # map is initialized, OCEAR is discovered
    client.post('/init', json={'map_size': 3, 'init_balance': 300, 'team': 'RED'})
    client.post('/agent/7', json={'type': 'ENGINEER_BOT', 'location': [1, 1]})
    new_map = [[None] * 3 for _ in range(3)]
    new_map[1][1] = {'type': 'OCEAN'}
    client.post('/agent/7/view', json={'map': new_map})

    monkeypatch.setattr(main.random, 'choice', lambda seq: seq[0])  # [-1, 0]
    resp = client.get('/agent/7/action')
    data = resp.get_json()
    assert data['type'] == 'DEPLOY'
    assert data['params']['power_type'] == 'WINDMILL'
    assert data['params']['d_loc'] in ([-1, 0], [0, 1], [1, 0], [0, -1])


def test_engineer_deploy_on_plains_with_prob(client, monkeypatch):
    client.post('/init', json={'map_size': 1, 'init_balance': 300, 'team': 'RED'})
    client.post('/agent/9', json={'type': 'ENGINEER_BOT', 'location': [0, 0]})
    client.post('/agent/9/view', json={'map': [[{'type': 'PLAINS'}]]})

    monkeypatch.setattr(main.random, 'random', lambda: 0.05)
    monkeypatch.setattr(main.random, 'choice', lambda seq: seq[-1])  # [0, -1]
    resp = client.get('/agent/9/action')
    data = resp.get_json()
    assert data['type'] == 'DEPLOY'
    assert data['params']['power_type'] == 'WINDMILL'
    assert data['params']['d_loc'] in ([-1, 0], [0, 1], [1, 0], [0, -1])


def test_engineer_move_fallback(client, monkeypatch):
    client.post('/init', json={'map_size': 1, 'init_balance': 300, 'team': 'RED'})
    client.post('/agent/5', json={'type': 'ENGINEER_BOT', 'location': [0, 0]})
    client.post('/agent/5/view', json={'map': [[{'type': 'PLAINS'}]]})

    monkeypatch.setattr(main.random, 'random', lambda: 0.99)
    monkeypatch.setattr(main.random, 'randint', lambda a, b: 1)
    resp = client.get('/agent/5/action')
    data = resp.get_json()
    assert data['type'] == 'MOVE'
    assert data['params']['d_loc'] == [1, 1]  

# NOT FOUND


def test_action_returns_none_when_agent_absent(client):
    resp = client.get('/agent/404/action')
    assert resp.status_code == 200
    assert resp.get_json() == {'type': 'NONE', 'params': {}}
