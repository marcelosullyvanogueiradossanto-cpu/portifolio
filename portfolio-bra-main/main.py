from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/', methods=['POST'])
def process_form():
    # 1. Capturando botões das habilidades
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')

    # 2. Armazenando os dados do formulário de Feedback em variáveis
    email_usuario = request.form.get('email')
    comentario_usuario = request.form.get('text')

    # Exemplo: Exibindo no terminal para verificar se deu certo
    if email_usuario and comentario_usuario:
        print(f"Novo Feedback Recebido!")
        print(f"E-mail: {email_usuario}")
        print(f"Comentário: {comentario_usuario}")

    # Retorna o template mantendo o estado desejado
    return render_template(
        'index.html', 
        button_python=button_python,
        email=email_usuario
    )


if __name__ == "__main__":
    app.run(debug=True)