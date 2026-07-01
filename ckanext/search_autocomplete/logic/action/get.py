from typing import Dict, List
from typing_extensions import TypedDict

import ckan.plugins.toolkit as tk

from ckanext.search_autocomplete.utils import (
    autocomplete_datasets,
    autocomplete_categories,
    Suggestion,
)


class AutocompleteDict(TypedDict):
    datasets: List[Suggestion]
    categories: List[Suggestion]


@tk.side_effect_free
def search_autocomplete(context, data_dict) -> AutocompleteDict:
    q = tk.get_or_bust(data_dict, "q")
    fq = data_dict.get("fq") or ""
    search_context = data_dict.get("search_context")

    fq_parts = []

    if fq:
        fq_parts.append(fq)

    if search_context == "molecule":
        fq_parts.append("+dataset_type:molecule")
    elif search_context == "dataset":
        fq_parts.append("+dataset_type:dataset")

    fq = " ".join(fq_parts)

    words = q.lower().split()

    if not words:
        return {
            "datasets": [],
            "categories": [],
        }

    datasets = autocomplete_datasets(words, fq)
    categories = autocomplete_categories(words, fq)

    return {
        "datasets": datasets,
        "categories": categories,
    }
