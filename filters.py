"""
Фильтрация данных по нашим ПВЗ (второй руководитель)
"""

# Наши ПВЗ
OUR_PVZ = {
    "ТАШ-28", "ТАШ-33", "ТАШ-62", "ТАШ-68", "ТАШ-75", "ТАШ-83",
    "ТАШ-84", "ТАШ-108", "ТАШ-115", "ТАШ-130", "ТАШ-131", "ТАШ-145",
    "FrТАШ-163", "FrТАШ-178", "FrТАШ-180", "FrТАШ-192", "FrТАШ-193",
    "FrТАШ-207", "FrТАШ-211", "FrТАШ-224", "FrТАШ-272"
}

# Наш ТУ
OUR_TU = ""


def normalize_pvz(name: str) -> str:
    """Нормализует название ПВЗ."""
    return (
        name.upper()
        .replace("TAШ", "ТАШ")
        .replace("ТAШ", "ТАШ")
        .replace("FRТАШ", "FrТАШ")
        .replace("FRTАШ", "FrТАШ")
        .replace("FR", "Fr")  # нормализуем Fr
        .strip()
    )


OUR_PVZ_NORMALIZED = {normalize_pvz(p) for p in OUR_PVZ}


def is_our_pvz(pvz_name: str) -> bool:
    """Проверяет, является ли ПВЗ нашим."""
    return normalize_pvz(pvz_name) in OUR_PVZ_NORMALIZED


def filter_our_data(rows: list) -> list:
    """
    Фильтрует данные по нашим ПВЗ.
    Можно также фильтровать по ТУ, но фильтрация по ПВЗ более точная.
    """
    return [r for r in rows if is_our_pvz(r.get("pvz", ""))]
