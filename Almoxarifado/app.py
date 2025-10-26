from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

ferramentas = []

@app.route('/')
def index():
    return render_template('index.html', ferramentas=ferramentas)

@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    if request.method == 'POST':
        nome = request.form['nome']
        quantidade = request.form['quantidade']
        estado = request.form['estado']

        ferramentas.append({
            'nome': nome,
            'quantidade': quantidade,
            'estado': estado
        })

        return redirect(url_for('index'))
    return render_template('cadastrar.html')

if __name__ == '__main__':
    app.run(debug=True)
