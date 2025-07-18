from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/weather/<city>')
def weather(city):
    unit = request.args.get('unit', 'celsius')

    # Simulated static weather data
    weather_data = {
        'London': {'temp': 20, 'condition': 'sunny'},
        'Paris': {'temp': 18, 'condition': 'cloudy'},
        'Delhi': {'temp': 35, 'condition': 'hot'},
        'Tokyo': {'temp': 26, 'condition': 'rainy'},
    }

    city_weather = weather_data.get(city, {'temp': 'N/A', 'condition': 'unknown'})
    return render_template('weather.html', city=city, unit=unit, weather=city_weather)

if __name__ == '__main__':
    app.run(debug=True)
