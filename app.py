import math
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# A dictionary of safe functions and constants from the math module
SAFE_FUNCTIONS = {
    'sin': math.sin,
    'cos': math.cos,
    'tan': math.tan,
    'asin': math.asin,
    'acos': math.acos,
    'atan': math.atan,
    'log': math.log,
    'log10': math.log10,
    'sqrt': math.sqrt,
    'pi': math.pi,
    'e': math.e,
    'pow': math.pow,
    'factorial': math.factorial,
    'rad': math.radians,
    'deg': math.degrees,
}

@app.route('/')
def index():
    """Renders the main calculator page."""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    """
    Receives a mathematical expression, evaluates it securely,
    and returns the result.
    """
    try:
        data = request.get_json()
        expression = data['expression']

        # Replace frontend function names with Python equivalents if necessary
        # e.g., ^ with ** for power
        expression = expression.replace('^', '**')

        # Evaluate the expression in a controlled environment
        result = eval(expression, {"__builtins__": None}, SAFE_FUNCTIONS)
        return jsonify({'result': result})
    except (SyntaxError, NameError, TypeError, ZeroDivisionError) as e:
        return jsonify({'error': f'Invalid Expression: {e}'}), 400
    except Exception as e:
        return jsonify({'error': f'An error occurred: {e}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
