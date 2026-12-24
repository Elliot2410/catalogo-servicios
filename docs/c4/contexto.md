# C4 nivel 1: Contexto

Muestra quién usa el sistema y con qué otros sistemas se comunica. No incluye detalles
internos, como la base de datos o los frameworks.

```mermaid
flowchart TB
    arquitecto["<b>Arquitecto</b><br/>[Persona]<br/>Documenta aplicaciones<br/>y sus dependencias"]
    seguridad["<b>Analista de seguridad</b><br/>[Persona]<br/>Busca riesgos en las<br/>aplicaciones y sus relaciones"]
    operaciones["<b>Operaciones</b><br/>[Persona]<br/>Atiende caídas<br/>de aplicaciones"]

    catalogo["<b>Catálogo de servicios</b><br/>[Sistema]<br/>Registra aplicaciones, responsables,<br/>ambientes y dependencias"]

    arquitecto -->|"Registra y actualiza aplicaciones"| catalogo
    seguridad -->|"Consulta aplicaciones y dependencias"| catalogo
    operaciones -->|"Consulta qué se afecta por una caída"| catalogo

    classDef persona fill:#08427b,color:#ffffff,stroke:#052e56
    classDef sistema fill:#1168bd,color:#ffffff,stroke:#0b4884
    class arquitecto,seguridad,operaciones persona
    class catalogo sistema
```

## Sistemas externos

Ninguno por ahora.

## Ideas para más adelante

- Notas técnicas y preguntas de seguridad para el arquitecto. No forma parte del alcance
  actual.
