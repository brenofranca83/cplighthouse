from jinja2 import Environment, FileSystemLoader

loader = FileSystemLoader("jinja/templates")
env = Environment(loader=loader)
template = env.get_template("homepage.html")

dependencias = [["reat", "1.8"], ["aspnet", "4.2"], ["angular", "3.0"]]

with open("jinja/output/index.html", "w", encoding="utf-8") as file:
    file.write("Dependencias:\n")

    for dependencia in dependencias:
        render = template.render(
            titulo="teste com o jinja",
            cor_fundo="#000",
            cor_texto="#FFF",
            nome=dependencia[0],
            versao=dependencia[1],
        )
        file.write(render)
