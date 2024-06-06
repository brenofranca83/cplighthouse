import csv
from pathlib import Path

from cplighthouse.core.abstract_layer import Recommendation, Requirement
from cplighthouse.core.technical_challenges import Challenge

current_file = Path(__file__).resolve()
current_folder = current_file.parent
requirements_file_path = current_folder / "Requisitos_TCs_Recomendacoes.csv"
if requirements_file_path.is_file():
    with open(requirements_file_path, "r", encoding="UTF-8") as csvfile:
        rows = 0
        reader = csv.reader(csvfile)
        columns = next(reader)
        for row in reader:
            row_dict = dict(zip(columns, row))
            tc_id = int(row_dict["TC_ID"])
            requirement = Requirement.from_dict(row_dict)
            recommendation = Recommendation.from_dict(row_dict)
            if tc_id not in (147, 74, 95, 100):
                challenge = Challenge(tc_id)  # noqa its an Enum
                challenge.description = row_dict["TC_Description"]
            else:
                print(f"Skipping TC_ID {tc_id}")
                print(f"{row_dict=}")
            rows += 1
