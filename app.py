from flask import Flask

app = Flask (__name__)

@app.route('/')
def home():
    return "Site Filme"

@app.route('/FilmeDoDia') #filme do dia 
def movie():
    return "ProjetoX, recomendação do Murillo. Confira"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)