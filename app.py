from flask import Flask
from datetime import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    data_atualizacao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    return f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Integrator Python Demo</title>

<style>
* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: Arial, Helvetica, sans-serif;
    background: radial-gradient(circle at top, #1d2f67, #020817);
    min-height: 100vh;
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 30px;
}}

.card {{
    width: 100%;
    max-width: 900px;
    background: rgba(255,255,255,.08);
    border: 1px solid rgba(255,255,255,.14);
    border-radius: 24px;
    padding: 40px;
    box-shadow: 0 20px 60px rgba(0,0,0,.4);
}}

.badge {{
    display: inline-block;
    background: rgba(249,67,104,.35);
    color: #ffd0dc;
    padding: 9px 18px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: bold;
    margin-bottom: 25px;
}}

h1 {{
    font-size: 64px;
    line-height: 1.05;
    font-weight: 800;
    margin-bottom: 25px;
}}

p {{
    color: #dbe0f2;
    font-size: 18px;
    line-height: 1.7;
    margin-bottom: 30px;
    max-width: 760px;
}}

.grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
    margin-bottom: 30px;
}}

.info {{
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.13);
    border-radius: 14px;
    padding: 18px;
}}

.info strong {{
    display: block;
    font-size: 14px;
    margin-bottom: 8px;
}}

.info span {{
    color: #d4d8e8;
    font-size: 13px;
}}

.btn {{
    display: inline-block;
    padding: 16px 26px;
    border-radius: 12px;
    background: linear-gradient(90deg, #ff5b87, #8d4cff);
    color: white;
    text-decoration: none;
    font-weight: bold;
    font-size: 16px;
}}

@media(max-width:768px) {{
    h1 {{
        font-size: 42px;
    }}

    .grid {{
        grid-template-columns: 1fr;
    }}

    .card {{
        padding: 28px;
    }}
}}
</style>
</head>

<body>

<div class="card">

    <div class="badge">
        Deploy via Git no Painel ICP!
    </div>

    <h1>
        Aplicativo Python<br>
        publicado com sucesso 🚀
    </h1>

    <p>
        Este é um projeto simples criado para demonstrar, em vídeo,
        como enviar um aplicativo Python para o GitHub e realizar
        o deploy automático através do Painel ICP.
    </p>

    <div class="grid">

        <div class="info">
            <strong>Linguagem</strong>
            <span>Python</span>
        </div>

        <div class="info">
            <strong>Framework</strong>
            <span>Flask</span>
        </div>

        <div class="info">
            <strong>Ambiente</strong>
            <span>production</span>
        </div>

        <div class="info">
            <strong>Atualizado em</strong>
            <span>{data_atualizacao}</span>
        </div>

    </div>

    <a href="/status" class="btn">
        Integrator Host - PAINEL ICP
    </a>

</div>

</body>
</html>
"""

@app.route("/status")
def status():
    return "Aplicação Python online"

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)