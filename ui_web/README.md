# Jarvis Web UI

Este proyecto añade una interfaz visual (UI) basada en Flask que provee:
- Editor/lector de código con guardado y verificación de sintaxis.
- Agenda (pendientes de la agenda local).
- Panel de interacción con Jarvis (con respuestas naturales y tono configurable).

Cómo ejecutar:
- Instalar dependencias: `pip install flask`
- Ejecutar: `python ui_web/app.py` (o `FLASK_APP=ui_web.app flask run`)
- Acceder a: http://localhost:5000/

Notas:
- Este UI está diseñada para funcionar con la capa de Jarvis existente en jarvis_app.
- Los archivos de código deben ubicarse en el directorio workspace/code (por defecto) o definir JARVIS_UI_CODE_ROOT.
