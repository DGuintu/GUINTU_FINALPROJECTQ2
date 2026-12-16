

from pyscript import document

# Dictionary mapping symbols/names to element data
ELEMENTS_DB = {
    "H": {"name": "Hydrogen", "symbol": "H", "number": 1, "category": "Reactive Nonmetal"},
    "HE": {"name": "Helium", "symbol": "He", "number": 2, "category": "Noble Gas"},
    "LI": {"name": "Lithium", "symbol": "Li", "number": 3, "category": "Alkali Metal"},
    "C": {"name": "Carbon", "symbol": "C", "number": 6, "category": "Reactive Nonmetal"},
    "N": {"name": "Nitrogen", "symbol": "N", "number": 7, "category": "Reactive Nonmetal"},
    "O": {"name": "Oxygen", "symbol": "O", "number": 8, "category": "Reactive Nonmetal"},
    "NE": {"name": "Neon", "symbol": "Ne", "number": 10, "category": "Noble Gas"},
    "NA": {"name": "Sodium", "symbol": "Na", "number": 11, "category": "Alkali Metal"},
    "FE": {"name": "Iron", "symbol": "Fe", "number": 26, "category": "Transition Metal"},
    "CU": {"name": "Copper", "symbol": "Cu", "number": 29, "category": "Transition Metal"},
    "AG": {"name": "Silver", "symbol": "Ag", "number": 47, "category": "Transition Metal"},
    "AU": {"name": "Gold", "symbol": "Au", "number": 79, "category": "Transition Metal"},
}

# Allow lookup by full element name as well
NAME_TO_SYMBOL = {data["name"].upper(): sym for sym, data in ELEMENTS_DB.items()}


def check_element(event=None):
    """Fetches user input and displays matching element details."""
    query = document.querySelector("#element-input").value.strip().upper()
    result_box = document.querySelector("#element-result")

    symbol_key = query if query in ELEMENTS_DB else NAME_TO_SYMBOL.get(query)

    if symbol_key:
        el = ELEMENTS_DB[symbol_key]
        result_box.innerHTML = f"""
            <div class="display-6 fw-bold text-success mb-1">{el['symbol']}</div>
            <h4 class="fw-bold text-dark mb-2">{el['name']}</h4>
            <div class="d-flex justify-content-center gap-2">
                <span class="badge bg-dark">Atomic #: {el['number']}</span>
                <span class="badge bg-success-subtle text-success border border-success-subtle">{el['category']}</span>
            </div>
        """
    else:
        result_box.innerHTML = f"""
            <div class="text-danger fw-semibold">
                <i class="bi bi-exclamation-triangle-fill me-1"></i>
                Element "{query}" not found in database. Try H, He, C, O, Na, Fe, Cu, Ag, or Au.
            </div>
        """