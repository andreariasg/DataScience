# Aplicación de reservas para centro de pilates

Aplicación web en Flask para que clientes reserven clases en un centro de pilates.

## Reglas implementadas

- Tipos de clase: `barre` y `reformer`.
- En cada horario solo puede impartirse **uno** de los dos tipos.
- Capacidad por tipo:
  - Barre: **5** plazas.
  - Reformer: **3** plazas.

## Ejecutar localmente

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Luego abre `http://127.0.0.1:5000`.

## Qué hace el sistema

- Muestra varios horarios disponibles.
- Si un horario aún no tiene reservas, el primer cliente que reserve fija el tipo de clase en ese horario.
- El sistema impide:
  - mezclar tipos de clase en el mismo horario,
  - sobrepasar la capacidad,
  - duplicar reserva del mismo cliente en el mismo horario.
