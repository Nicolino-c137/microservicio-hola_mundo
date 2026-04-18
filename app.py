from flask import Flask

app = Flask(__name__)

@app.route('/hola_mundo', methods=['GET'])
def hola_mundo():
	return "Hola mundo, esta es una prueba de docker desde mi compu con ubuntu"

if __name__ == '__main__':
	app.run(debug=True)
