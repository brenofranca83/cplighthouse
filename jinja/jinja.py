import json

from jinja2 import Environment, FileSystemLoader

section_list = []
text_list = []
data = dict

with open("data.json", "r", encoding="utf-8") as file:
    dados = json.load(file)

loader = FileSystemLoader("jinja/templates")
env = Environment(loader=loader)
template = env.get_template("homepage.html")

with open("jinja/output/index.html", "w", encoding="utf-8") as file:
    for title_json in dados:
        name_stack = title_json

        text = dados[title_json]

        for data_dict in text:
            data = data_dict
            for section in data_dict:
                if "dependencies" in section:
                    dependency_list = data_dict[section]
                    section_list.append(section)
                    text_list.append(0)
                else:
                    data_list = data_dict[section]
                    section_list.append(section)
                    text_list.append(data_list)

    render = template.render(
        name=name_stack,
        data_dict=data,
        subtitle_list=section_list,
        text_list=text_list,
        dependency_list=dependency_list,
    )
    file.write(render)
