import json

from jinja2 import Environment, FileSystemLoader

section_list = []
text_list = []

with open("data.json", "r", encoding="utf-8") as file:
    dados = json.load(file)

loader = FileSystemLoader("jinja/templates")
env = Environment(loader=loader)
template = env.get_template("invoice.html")

with open("jinja/output/index.html", "w", encoding="utf-8") as file:
    for title_json in dados:
        name_stack = title_json

        text = dados[title_json]

        for data_dict in text:
            for section in data_dict:
                if "dependencies" in section:
                    dependencies = data_dict[section]
                    section_list.append(section)

                    for name_version in dependencies:
                        text_list.append(name_version)
                else:
                    data_list = data_dict[section]
                    section_list.append(section)
                    text_list.append(data_list)

    render = template.render(
        name=name_stack, subtitle_list=section_list, text_list=text_list
    )
    file.write(render)
