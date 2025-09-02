from flask import Flask, session, redirect, url_for, render_template, request

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Cambia esto por una clave segura en producción

@app.route('/')
def index():
    # Inicialización de visitas y reinicios
    if 'visitas' not in session:
        session['visitas'] = 0
    if 'reinicios' not in session:
        session['reinicios'] = 0
    visitas = session['visitas']
    reinicios = session['reinicios']
    return render_template('index.html', visitas=visitas, reinicios=reinicios)

@app.route('/aumentar', methods=['POST'])
def aumentar():
    if 'visitas' in session:
        session['visitas'] += 2
    else:
        session['visitas'] = 2
    return redirect(url_for('index'))

@app.route('/reiniciar', methods=['POST'])
def reiniciar():
    session['visitas'] = 0
    if 'reinicios' in session:
        session['reinicios'] += 1
    else:
        session['reinicios'] = 1
    return redirect(url_for('index'))

@app.route('/aumentar_custom', methods=['POST'])
def aumentar_custom():
    cantidad = request.form.get('cantidad', type=int)
    if cantidad is not None:
        if 'visitas' in session:
            session['visitas'] += cantidad
        else:
            session['visitas'] = cantidad
    return redirect(url_for('index'))

@app.route('/destruir_sesion')
def destruir_sesion():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
