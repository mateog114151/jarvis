import os
import json
import py_compile
from flask import Flask, request, jsonify, render_template

from jarvis_app.engine import JarvisEngine


def _safe_join(root, *paths):
    base = os.path.abspath(root)
    p = os.path.abspath(os.path.join(base, *paths))
    if not p.startswith(base):
        raise ValueError("Invalid path")
    return p


CODE_ROOT = os.environ.get("JARVIS_UI_CODE_ROOT", os.path.join(os.getcwd(), "workspace", "code"))
AGENDA_PATH = os.environ.get("JARVIS_UI_AGENDA", os.path.join(os.getcwd(), "agenda.json"))

app = Flask(__name__, static_folder=None, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

_ENGINE = JarvisEngine(tone='neutral')


def _load_json(path):
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def _save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/load-code', methods=['GET'])
def load_code():
    rel = request.args.get('path', '')
    try:
        fpath = _safe_join(CODE_ROOT, rel)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        return jsonify({'ok': True, 'path': rel, 'content': content})
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})


@app.route('/save-code', methods=['POST'])
def save_code():
    data = request.json or {}
    rel = data.get('path', '')
    content = data.get('content', '')
    try:
        fpath = _safe_join(CODE_ROOT, rel)
        os.makedirs(os.path.dirname(fpath), exist_ok=True)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        return jsonify({'ok': True})
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})


@app.route('/syntax-check', methods=['POST'])
def syntax_check():
    data = request.json or {}
    rel = data.get('path', '')
    try:
        fpath = _safe_join(CODE_ROOT, rel)
        py_compile.compile(fpath, doraise=True)
        return jsonify({'ok': True, 'message': 'Syntax OK'})
    except py_compile.PyCompileError as e:
        return jsonify({'ok': False, 'error': str(e)})
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})


@app.route('/agenda', methods=['GET', 'POST'])
def agenda():
    global AGENDA_PATH
    if request.method == 'GET':
        data = _load_json(AGENDA_PATH)
        return jsonify({'ok': True, 'agenda': data})
    else:
        item = request.json or {}
        data = _load_json(AGENDA_PATH)
        data.append(item)
        _save_json(AGENDA_PATH, data)
        return jsonify({'ok': True, 'item': item})


@app.route('/notes', methods=['GET', 'POST'])
def notes():
    brain = os.path.join(os.getcwd(), 'jarvis_brain.json')
    if request.method == 'GET':
        data = _load_json(brain) if os.path.exists(brain) else {}
        return jsonify({'ok': True, 'notes': data.get('notes', [])})
    else:
        data = request.json or {}
        brain_data = _load_json(brain) if os.path.exists(brain) else {}
        brain_data.setdefault('notes', []).append({"text": data.get('text', ''), 'time': __import__('datetime').datetime.now().isoformat()})
        _save_json(brain, brain_data)
        return jsonify({'ok': True, 'notes': brain_data['notes']})


@app.route('/jarvis', methods=['POST'])
def jarvis_chat():
    data = request.json or {}
    text = data.get('text', '')
    tone = data.get('tone', 'neutral')
    global _ENGINE
    _ENGINE.tone = tone if tone in ['neutral','friendly','formal','playful'] else 'neutral'
    resp = _ENGINE.respond(text)
    return jsonify({'ok': True, 'response': resp})


def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('UI_PORT', 5000)))


if __name__ == '__main__':
    run()
