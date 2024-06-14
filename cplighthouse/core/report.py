import csv
from pathlib import Path
from typing import Union

from cplighthouse.core.abstract_layer import Recommendation, Requirement
from cplighthouse.core.technical_challenges import Challenge, DeduplicatedChallenges


class ChallengesLoader:
    def __init__(self, challenges_csv: Union[str, Path, None] = None):
        if challenges_csv is None:
            _current_file = Path(__file__).resolve()
            _current_folder = _current_file.parent
            _requirements_file = _current_folder / "Requisitos_TCs_Recomendacoes.csv"
            self.challenges_csv = _requirements_file
        else:
            self.challenges_csv = Path(challenges_csv)
        self.challenges = self.load_descriptions()

    def load_descriptions(self) -> set[Challenge]:
        challenge_list = []
        with open(self.challenges_csv, "r", encoding="UTF-8") as csvfile:
            reader = csv.reader(csvfile)
            columns = next(reader)
            for row in reader:
                row_dict = dict(zip(columns, row))
                tc_id = int(row_dict["TC_ID"])
                if not DeduplicatedChallenges.is_a(tc_id):
                    challenge = Challenge(tc_id)  # noqa its an Enum
                    challenge.description = row_dict["TC_Description"]
                    requirement = Requirement.factory(row_dict, challenge)
                    recommendation = Recommendation.factory(row_dict, challenge)
                    challenge.requirement = requirement
                    challenge.recommendation = recommendation
                    challenge_list.append(challenge)
                else:
                    print(f"Skipping TC_ID {tc_id}")
                    print(f"{row_dict=}")
        challenge_set = set(challenge_list)
        return challenge_set


loader = ChallengesLoader()
