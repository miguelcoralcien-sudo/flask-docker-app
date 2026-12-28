from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    """Главная страница"""
    return jsonify({
        'message': 'Flask-приложение работает в Docker!',
        'status': 'ok'
    }), 200

@app.route('/info')
def info():
    """Информация о приложении"""
    return jsonify({
        'app': 'Flask Docker App',
        'version': '1.0',
        'endpoints': ['/', '/info', '/calc/<a>/<b>'],
        'description': 'Простое Flask-приложение в Docker-контейнере'
    }), 200

@app.route('/calc/<int:a>/<int:b>')
def calc(a, b):
    """Калькулятор: сложение, вычитание, умножение, деление"""
    return jsonify({
        'a': a,
        'b': b,
        'sum': a + b,
        'difference': a - b,
        'product': a * b,
        'division': a / b if b != 0 else 'Деление на ноль невозможно'
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)