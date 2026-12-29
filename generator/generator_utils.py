import random
from pathlib import Path
from enum import Enum
from dataclasses import dataclass, fields, asdict

class Defect(Enum):
    DUPLICATE = "duplicate"
    MISNAMED = "misnamed"
    MISSING = "missing"
    MISPLACED = "misplaced"
    NO_ID = "no_id"
    ORPHANED = "orphaned"
    NONE = "none"

@dataclass(frozen=True)
class Case():
    case_id: str
    client_last: str
    client_first: str
    matter_type : str
    status: str
    
    @classmethod
    def get_keys(cls) -> list[str]:
        return [f.name for f in fields(cls)]
    
    def as_dict(self) -> dict: 
        return asdict(self)


matter_types = ["criminal", "family", "immigration", "civil"]



def make_case(number, fake):
    return Case(
        case_id=f"BK-2026-{number + 1:05d}",
        client_last=fake.last_name(),
        client_first=fake.first_name(),
        matter_type=random.choice(matter_types),
        status=random.choice(["open", "closed"])
    )


def make_folder(matter_type, name):
    folder = Path("data") / "files" / matter_type / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "notes.txt").write_text("Fake case notes\n")
   
def get_answer_key(case_id, folder, defect):
    if not isinstance(defect, Defect):
        raise TypeError(f"Expected Defect, got {type(defect).__name__}")
    return {
                 "case_id": case_id,
                 "folder" : folder,
                 "defect": defect.value,
             }

def add_typo(last_name):
    name_len = len(last_name)
    sliced_name = random.randrange(name_len)
    last_name = last_name[:sliced_name] + last_name[sliced_name + 1:]
    return last_name

def folder_name_builder(*names):
    return "_".join(names)
    