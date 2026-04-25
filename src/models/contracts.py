from typing import TypedDict


class PokemonDetail(TypedDict):
    name: str
    height: int
    weight: int
    base_experience: int | None
    types: list[str]


class ApiFieldInspectionReport(TypedDict):
    endpoint: str
    total_fields: int
    simple_fields: list[str]
    list_fields: list[str]
    dict_fields: list[str]
    other_fields: list[str]
