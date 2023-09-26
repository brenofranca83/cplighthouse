import json

from jinja2 import Environment, FileSystemLoader

with open("data.json", "r", encoding="utf-8") as file:
    dados = json.load(file)

loader = FileSystemLoader("jinja/templates")
env = Environment(loader=loader)
template = env.get_template("homepage.html")


with open("jinja/output/index.html", "w", encoding="utf-8") as file:
    render = template.render(
        title="Report",
    )
    file.write(render)

    for title_json in dados:
        render = template.render(name=title_json)
        file.write(render)
        text = dados[title_json]

        for texts in text:
            for key in texts:
                data_list = texts[key]
                render = template.render(key=key, text=data_list)
                file.write(render)
