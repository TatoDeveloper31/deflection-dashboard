# Dashboard — Análisis de Deflexión de Viga

Frontend component for beam deflection analysis. Reads beam data from a JSON file and renders:
- Deflection curve (distance vs deflection)
- Deflection histogram per measurement point
- Elastic moduli table (E1, E2, E3)

## Setup

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

By default it loads `sample_data.json`. To point it at real data pass a query param:

```
http://localhost:8501/?data=path/to/your_data.json
```

## JSON schema

```json
{
  "distances_mm":   [0, 200, 300, 450, 600, 900, 1200],
  "deflections_mm": [0, -1.2, -2.1, -3.5, -5.2, -8.0, -11.5],
  "H1_mm": 8.80,
  "H2_mm": 6.06,
  "elastic_moduli": [
    { "label": "E1", "value_mpa": 200000 },
    { "label": "E2", "value_mpa": 30000  },
    { "label": "E3", "value_mpa": 10000  }
  ]
}
```

`distances_mm` and `deflections_mm` must have the same length.
