import random

# team-1: https://python-beginning.prjctr.com/join/qx7Yj9kUDOropTEWOG5Hhg
from flask import Flask, request, jsonify

app = Flask(__name__)

DB = {}

CONTEXT = {
    'round': 0,
    'map': None,
    'size': None,
    'balance': None,
    'team': None,
}


# Bots API

@app.route('/health')
def health():
    return '', 200


@app.route('/init', methods=['POST'])
def init():
    data = request.get_json()

    try:
        size = int(data['map_size'])
        balance = int(data['init_balance'])
    except KeyError as e:
        return jsonify({'error': f'missing field: {e.args[0]}'}), 400

    team = data.get('team')
    if isinstance(team, str):
        team = team.upper()

    CONTEXT['map'] = [[None] * size for _ in range(size)]
    CONTEXT['size'] = size
    CONTEXT['balance'] = balance
    CONTEXT['team'] = team

    DB.clear()

    return '', 200


@app.route('/round', methods=['POST'])
def round_():
    data = request.get_json(silent=True) or {}

    # update data
    if 'round' in data:
        try:
            CONTEXT['round'] = int(data['round'])
        except (TypeError, ValueError):
            pass

    if 'balance' in data:
        try:
            CONTEXT['balance'] = int(data['balance'])
        except (TypeError, ValueError):
            pass

    return '', 200


# Agents API

@app.route('/agent/<int:agent_id>/action', methods=['GET'])
def get_action(agent_id: int):
    agent = DB.get(agent_id)
    if not agent:
        return jsonify({'type': 'NONE', 'params': {}}), 200

    if agent['type'] == 'FACTORY':
        engineers = sum(1 for a in DB.values() if a.get('type') == 'ENGINEER_BOT')
        if engineers < 2:
            return jsonify({
                'type': 'BUILD_BOT',
                'params': {
                    'd_loc': [random.choice([-1, 1]), random.choice([-1, 1])]
                }
            })
        elif sum((agent.get('warehouse') or {}).values()) < 3:
            return jsonify({
                'type': 'ASSEMBLE_POWER_PLANT',
                'params': {
                    'power_type': 'WINDMILL'
                }
            })
        else:
            return jsonify({'type': 'NONE', 'params': {}})

    if agent['type'] == 'ENGINEER_BOT':
        loc = agent.get('location') or [0, 0]
        x, y = loc[0], loc[1]
        tile = CONTEXT['map'][x][y] if CONTEXT.get('map') else None

        if tile is None:
            return jsonify({'type': 'EXPLORE', 'params': {}})

        t = tile.get('type')
        if t == 'OCEAN':
            return jsonify({
                'type': 'DEPLOY',
                'params': {
                    'power_type': 'WINDMILL',
                    'd_loc': random.choice([[-1, 0], [0, 1], [1, 0], [0, -1]])
                }
            })
        elif t == 'PLAINS' and random.random() < 0.1:
            return jsonify({
                'type': 'DEPLOY',
                'params': {
                    'power_type': 'WINDMILL',
                    'd_loc': random.choice([[-1, 0], [0, 1], [1, 0], [0, -1]])
                }
            })
        else:
            return jsonify({
                'type': 'MOVE',
                'params': {
                    'd_loc': [random.randint(-1, 1), random.randint(-1, 1)]
                }
            })

    return jsonify({'type': 'NONE', 'params': {}})


@app.route('/agent/<int:agent_id>', methods=['DELETE', 'POST', 'PATCH'])
def update_agent(agent_id: int):
    if request.method == 'POST':
        payload = request.get_json(silent=True) or {}
        # sync id
        payload.setdefault('id', agent_id)
        DB[agent_id] = payload
        return '', 200

    elif request.method == 'PATCH':
        patch = request.get_json(silent=True) or {}
        # check if there is an agent
        if agent_id not in DB:
            DB[agent_id] = {'id': agent_id}
        # updates
        DB[agent_id].update(patch)
        return '', 200

    elif request.method == 'DELETE':
        # idempotent: delete if it exists; return 200
        DB.pop(agent_id, None)
        return '', 200


@app.route('/agent/<int:agent_id>/view', methods=['POST'])
def explore(agent_id: int):
    data = request.get_json(silent=True) or {}
    new_map = data.get('map')
    if not isinstance(new_map, list):
        return '', 200

    # identify the size and initialize the map
    size = CONTEXT.get('size') or len(new_map)
    if CONTEXT.get('map') is None:
        CONTEXT['map'] = [[None] * size for _ in range(size)]
        CONTEXT['size'] = size

    # merge
    max_x = min(size, len(new_map))
    for x in range(max_x):
        row = new_map[x]
        if not isinstance(row, list):
            continue
        max_y = min(size, len(row))
        for y in range(max_y):
            cell = row[y]
            if cell is not None:
                CONTEXT['map'][x][y] = cell

    return '', 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
