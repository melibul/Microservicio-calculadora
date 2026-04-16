from flask import Flask, request, jsonify

app = Flask(__name__)

def obtener_parametros():
    """Helper para extraer 'a' y 'b' de los argumentos de la URL."""
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        return a, b, None
    except (TypeError, ValueError):
        return None, None, "Parámetros 'a' y 'b' deben ser números válidos."

@app.route('/sumar', methods=['GET'])
def sumar():
    a, b, error = obtener_parametros()
    if error: return jsonify({"error": error}), 400
    return jsonify({"operacion": "suma", "a": a, "b": b, "resultado": a + b})

@app.route('/restar', methods=['GET'])
def restar():
    a, b, error = obtener_parametros()
    if error: return jsonify({"error": error}), 400
    return jsonify({"operacion": "resta", "a": a, "b": b, "resultado": a - b})

@app.route('/multiplicar', methods=['GET'])
def multiplicar():
    a, b, error = obtener_parametros()
    if error: return jsonify({"error": error}), 400
    return jsonify({"operacion": "multiplicacion", "a": a, "b": b, "resultado": a * b})

@app.route('/dividir', methods=['GET'])
def dividir():
    a, b, error = obtener_parametros()
    if error: return jsonify({"error": error}), 400
    if b == 0:
        return jsonify({"error": "No se puede dividir por cero"}), 400
    return jsonify({"operacion": "division", "a": a, "b": b, "resultado": a / b})

if __name__ == '__main__':
    # host='0.0.0.0' es fundamental para Docker
    app.run(host='0.0.0.0', port=5000, debug=True)
