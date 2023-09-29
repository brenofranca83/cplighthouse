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

        for data_dict in text:
            for section in data_dict:
                if "dependencies" in section:
                    dependencies = data_dict[section]
                    render = template.render(subtitle=section)
                    file.write(render)
                    for name_version in dependencies:
                        render = template.render(text=name_version)
                        file.write(render)

                else:
                    data_list = data_dict[section]
                    render = template.render(subtitle=section, text=data_list)
                    file.write(render)
