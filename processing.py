# processing.py
import re
from collections import defaultdict
from typing import List, Dict, Any

from config import CATEGORIES

def parse_expenses(text: str) -> List[Dict[str, Any]]:
    """
    Analiza una cadena de texto para extraer una lista de gastos.
    Utiliza expresiones regulares para encontrar patrones como 'item precio'.
    """
    expenses = []
    # 1. Dividir la entrada por comas para procesar cada gasto por separado.
    #    Ej: "OXXO 45, Uber 120" -> ["OXXO 45", " Uber 120"]
    parts = text.split(',')

    # 2. Regex para encontrar el último número en una cadena.
    #    Esto nos permite capturar el precio de forma más fiable.
    pattern = re.compile(r'([\d\.]+)$')

    for part in parts:
        match = pattern.search(part.strip())
        if not match:
            continue # Ignora partes que no tienen un número al final.

        amount_str = match.group(1)
        # El item es todo lo que está antes del monto.
        item_str = part[:match.start()].strip()

        try:
            expenses.append({"item": item_str, "amount": float(amount_str)})
        except ValueError:
            print(f"Error al convertir '{amount_str}' a número para el item '{item_str}'.")
            continue
    return expenses

def categorize_expenses(expenses: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Añade una categoría a cada gasto basado en palabras clave."""
    keyword_to_category = {
        keyword: category 
        for category, keywords in CATEGORIES.items() 
        for keyword in keywords
    }

    for expense in expenses:
        item_lower = expense["item"].lower()
        expense["category"] = "Otros" # Categoría por defecto
        for keyword, category in keyword_to_category.items():
            if keyword in item_lower:
                expense["category"] = category
                break
    return expenses

def analyze_expenses(expenses: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calcula el total, la categoría más costosa y genera una observación."""
    if not expenses:
        return {"total": 0, "most_expensive_category": "N/A", "observation": "No se encontraron gastos para analizar."}

    total_spent = sum(e["amount"] for e in expenses)
    category_totals = defaultdict(float)
    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]
    
    most_expensive_category = max(category_totals, key=category_totals.get)

    percentage = (category_totals[most_expensive_category] / total_spent) * 100
    observation = (f"Tu mayor área de gasto es '{most_expensive_category}', "
                   f"representando el {percentage:.0f}% de tus gastos registrados.")
    
    return {"total": total_spent, "most_expensive_category": most_expensive_category, "observation": observation}

def process_text_message(text: str) -> str:
    """
    Función principal que orquesta todo el proceso de análisis.
    """
    parsed_expenses = parse_expenses(text)
    if not parsed_expenses:
        return "No pude identificar ningún gasto en tu mensaje. Por favor, usa el formato: 'item precio, item2 precio2'."

    categorized_expenses = categorize_expenses(parsed_expenses)
    analysis = analyze_expenses(categorized_expenses)

    # Formatear respuesta para Telegram
    response = (
        f"📊 **Resumen de tus Gastos** 📊\n\n"
        f"💰 **Total Gastado:** ${analysis['total']:,.2f}\n\n"
        f"🏆 **Categoría con Mayor Gasto:** {analysis['most_expensive_category']}\n\n"
        f"💡 **Observación:**\n{analysis['observation']}"
    )
    
    return response