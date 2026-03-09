from flask import Flask, render_template, request

app = Flask(__name__)

app.secret_key = 'b183a6b8e238334d0497bc1e275c0749db84af0e4667ef864af6d4890b8c63a7'


LENGTH_UNITS = {
    'mm': 0.001,
    'cm' : 0.01,
    'm' : 1,
    'km': 1000,
    'in': 0.0254,
    'ft': 0.3048,
    'yd': 0.9144,
    'mi': 1609.34
}

WEIGHT_UNITS = {
    'mg': 0.000001,
    'g' : 0.001,
    'kg': 1,
    'oz': 0.0283495,
    'lb': 0.453592,
}

TEMPERATURE_UNITS = {
    'celsius': {
        'to_celsius': lambda c: c,
        'from_celsius': lambda c: c,
    },

    'fahrenheit': {
        'to_celsius': lambda f: (f - 32) * 5/9,
        'from_celsius': lambda c: c * 9/5 + 32,
    },

    'kelvin': {
        'to_celsius' : lambda k : k - 273.15,
        'from_celsius': lambda c: c + 273.15,
    }
}



@app.route("/", methods=['GET', 'POST'])
def home():

    app_type = request.args.get('app')

    unit_mappings = {
    'length': LENGTH_UNITS,
    'weight': WEIGHT_UNITS,
    'temperature': TEMPERATURE_UNITS,
    }

    units = unit_mappings.get(app_type, LENGTH_UNITS)
    result = None

    if request.method == 'POST':
        from_value = float(request.form.get("from_value"))
        from_unit = request.form.get("from_unit")
        to_unit = request.form.get("to_unit")

        if app_type == 'temperature':
            cel_value = units[from_unit]['to_celsius'](from_value)
            result = units[to_unit]['from_celsius'](cel_value)
        else:
            result = from_value * (units[from_unit] / units[to_unit]) 
    
    return render_template('index.html', app_type=app_type, units=units, result=result)


if __name__ == "__main__":
    app.run(debug=True)