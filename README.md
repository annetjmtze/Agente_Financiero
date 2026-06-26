# Mini Agente Financiero - Bot de Telegram

Este es un prototipo de un bot de Telegram que funciona como un mini agente financiero. Puede recibir una lista de gastos en texto libre, analizarla y devolver un resumen.

## Características

-   **Extracción de Gastos**: Analiza mensajes de texto para identificar items y montos (ej. `Uber 120, Comida 380`).
-   **Categorización Automática**: Asigna una categoría a cada gasto (ej. Transporte, Comida) basado en palabras clave.
-   **Análisis Básico**: Calcula el total gastado, la categoría más costosa y genera una observación sobre el patrón de gasto.

## Demo

**Tú envías:**
```
Supermercado 950.50, Netflix 219, gasolina 500, cafe con amigos 180
```

**El bot responde:**
```
📊 **Resumen de tus Gastos** 📊

💰 **Total Gastado:** $1,849.50

🏆 **Categoría con Mayor Gasto:** Comida

💡 **Observación:**
Tu mayor área de gasto es 'Comida', representando el 61% de tus gastos registrados.
```

## Configuración y Ejecución Local

Sigue estos pasos para ejecutar el bot en tu propia máquina.

### Prerrequisitos

-   Python 3.8+
-   Un token de bot de Telegram (puedes obtenerlo de BotFather).

### Pasos

1.  **Clona el repositorio:**
    ```bash
    git clone https://github.com/tu-usuario/agente-financiero.git
    cd agente-financiero
    ```

2.  **Crea un entorno virtual e instala las dependencias:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Configura tu token:**
    Crea un archivo llamado `.env` en la raíz del proyecto y añade tu token:
    ```
    TELEGRAM_TOKEN="TU_TOKEN_AQUI"
    ```

4.  **Ejecuta el bot:**
    ```bash
    python main.py
    ```

## Decisiones de Diseño y Arquitectura

Este proyecto fue construido siguiendo principios de software para asegurar que sea legible, mantenible y escalable.

-   **Arquitectura Modular**: El código está separado por responsabilidades:
    -   `main.py`: Maneja la lógica del bot de Telegram (recibir/enviar mensajes).
    -   `processing.py`: Contiene el "cerebro" del agente. Toda la lógica de negocio para procesar texto, categorizar y analizar gastos reside aquí. No sabe nada sobre Telegram.
    -   `config.py`: Almacena configuraciones como las categorías, permitiendo una fácil extensión sin modificar el código.

-   **Lógica Directa vs. LLM**: Se optó por **lógica directa** (expresiones regulares y diccionarios) para el parsing y la categorización. Para un formato de entrada semi-estructurado como el actual, esta aproximación es más rápida, predecible, robusta y no tiene costos asociados. Un LLM sería una mejor opción si el bot necesitara entender lenguaje natural mucho más complejo y conversacional.

-   **Manejo de Errores**: Se implementó manejo de errores básicos para entradas inválidas (ej. un gasto sin precio) y un `try-except` general en el manejador de mensajes para prevenir que el bot se caiga por un error inesperado.