import json

from jinja2 import Environment, FileSystemLoader

with open("data.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

loader = FileSystemLoader("jinja/templates")
env = Environment(loader=loader)
template = env.get_template("homepage.html")


with open("jinja/output/index.html", "w", encoding="utf-8") as file:
    render = template.render(
        titulo="Relatório",
    )
    file.write(render)

    for chave in dados:
        render = template.render(nome=chave)
        file.write(render)
        texto = dados[chave]

        for textos in texto:
            for key in textos:
                lista = textos[key]
                render = template.render(chave=key, texto=lista)
                file.write(render)
