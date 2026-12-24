# ADR-001: Elección del stack

- Estado: Aceptado
- Fecha: 2026-12-24

## Contexto

Construimos un catálogo para registrar aplicaciones, responsables, ambientes y las
dependencias entre aplicaciones. Debe responder qué se afecta si una aplicación se cae.

Condiciones del proyecto:

- Lo desarrolla una sola persona, estudiante, con experiencia en proyectos escolares.
- Es un proyecto personal para practicar desarrollo, DevOps y arquitectura, y para
  mostrarlo como portafolio.
- El presupuesto es muy limitado.

## Decisión

- **Backend: FastAPI.** El proyecto es una API con frontend separado. FastAPI valida los
  datos y genera la documentación a partir de los tipos de Python. Además, ya lo practiqué.
- **Base de datos: PostgreSQL.** La mayoría de los datos son tablas, las llaves foráneas
  impiden dependencias hacia aplicaciones inexistentes y las consultas recursivas permiten
  recorrer cadenas de dependencias.
- **Infraestructura: AWS con Terraform.** Quiero practicar herramientas que se usan en
  trabajos de DevOps y arquitectura. Terraform permite crear el ambiente para practicar y
  destruirlo después, lo que ayuda a controlar el gasto.

## Alternativas consideradas

| Alternativa | A favor | Por qué no ahora |
|---|---|---|
| Django | Incluye panel de administración, usuarios y ORM | Trae más de lo que necesita esta API |
| Neo4j | Recorre muchas relaciones con facilidad | Otra tecnología que aprender y operar, sin necesidad a este tamaño |
| VPS | Más barato y simple | Permite practicar menos los servicios administrados de la nube |

## Consecuencias

A favor:

- El stack coincide con los objetivos de aprendizaje.
- Una sola base de datos cubre todo el sistema.

En contra:

- AWS puede generar cobros, sobre todo por la base de datos, los contenedores y el
  balanceador. Antes de usarlo configuraremos MFA y alertas de presupuesto.
- Con FastAPI hay que construir partes que Django ya incluye, como el panel de
  administración.
- Las consultas recursivas son más difíciles de escribir que en una base de grafos.
- Son muchas herramientas para una persona, por eso se incorporan por etapas.

Reconsideraríamos esta decisión si:

- El costo de AWS supera el presupuesto: pasaríamos a un VPS o a un ambiente local.
- El grafo crece tanto que los recorridos en PostgreSQL resultan lentos.
