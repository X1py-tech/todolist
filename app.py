from flask import Flask
from flask import render_template
from flask import request
from flask import redirect, url_for

app = Flask(__name__)
tarefas = []

@app.route("/")
def homepage():
    return render_template("index.html", tarefas = tarefas)

@app.route("/add", methods=["POST"])
def adicionar():
    tarefa = request.form.get("tarefa")

    if tarefa:  
        tarefas.append({
            "tarefa": tarefa,
            "feito": False
        })

    return redirect(url_for("homepage"))

@app.route("/delete/<int:index>", methods=["POST"])
def apagar(index):
    if 0 <= index < len(tarefas):
        tarefas.pop(index)

    return redirect(url_for("homepage"))

@app.route("/done/<int:index>", methods=["POST"])
def feito(index):
    if 0 <= index < len(tarefas):
        tarefas[index]["feito"] = not tarefas[index]["feito"]
    
    return redirect(url_for("homepage"))

if __name__ == "__main__":
    app.run(debug=True)
