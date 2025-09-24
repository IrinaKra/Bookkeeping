import main


def test_health(client):
    r = client.get('/health')
    assert r.status_code == 200


def test_init_sets_map_and_clears_db(client):
    main.DB[99] = {'type': 'ENGINEER_BOT'}

    payload = {
        'map_size': 3,
        'init_balance': 230,
        'team': 'RED',
    }
    r = client.post('/init', json=payload)
    assert r.status_code == 200

    # map & size
    assert main.CONTEXT['size'] == 3
    assert main.CONTEXT['map'] == [[None] * 3 for _ in range(3)]

    # balance & team
    assert main.CONTEXT['balance'] == 230
    assert main.CONTEXT.get('team') == 'RED' 

    # DB clean
    assert main.DB == {}


def test_round_updates(client):
    r = client.post('/round', json={'round': 7})
    assert r.status_code == 200
    assert main.CONTEXT['round'] == 7


def test_round_updates_balance(client):
    r = client.post('/round', json={'balance': 190})
    assert r.status_code == 200
    assert main.CONTEXT['balance'] == 190


def test_agent_crud_post_patch_delete(client):
    client.post('/init', json={'map_size': 2})
    # POST
    r1 = client.post('/agent/10', json={'type': 'ENGINEER_BOT', 'location': (1, 1)})
    assert r1.status_code == 200
    # PATCH
    r2 = client.patch('/agent/10', json={'location': (0, 0)})
    assert r2.status_code == 200
    assert tuple(main.DB[10]['location']) == (0, 0)
    # DELETE
    r3 = client.delete('/agent/10')
    assert r3.status_code == 200
    assert 10 not in main.DB
