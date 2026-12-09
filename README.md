# Antimicrobial Peptide Manager

A desktop information system for integrating, querying, curating and exporting antimicrobial peptide (AMP) data from specialised scientific sources.

**Sole developer:** Dora Leonor Rodríguez Galpert  
**Context:** Second-year research and work-placement project, BSc in Computer Science, Universidad Central “Marta Abreu” de Las Villas (UCLV), Cuba  
**Dataset:** 10,940 antimicrobial peptide records loaded into PostgreSQL  
**Stack:** Java · JavaFX · JDBC · PostgreSQL · Python · Maven · Apache POI

![Main window](docs/images/main-window.png)

## Why this project?

Antimicrobial peptide information is distributed across specialised repositories such as DRAMP and general protein knowledge bases such as UniProt. Their identifiers, formats and levels of curation differ, which makes unified querying and controlled editing difficult.

This project integrates those sources into a single relational model and provides a desktop application in which editing permissions are enforced by PostgreSQL itself, not only by the user interface.

## Highlights

- **10,940 AMP records** integrated and loaded into a PostgreSQL database.
- Relational schema with **20 tables and 2 views** covering peptide structure, clinical stability, post-translational modifications, biological activity, target organisms, publications and data sources.
- Python ETL pipelines for extracting, transforming and loading data from **DRAMP and UniProt**, including enrichment from related scientific sources.
- **Role-based access control enforced at the database-engine level** for administrator, curator and viewer roles.
- Database triggers that validate amino-acid sequences, calculate sequence length and maintain update timestamps.
- Layered JavaFX application organised into model, DAO, service, security and controller packages.
- Nine-tab peptide detail form with deferred saving of related information.
- Search, role-aware editing, logical deactivation and Excel export, including export for read-only users.

## Skills demonstrated

- Relational database design and normalisation
- Data integration and ETL with Python
- PostgreSQL roles, privileges, views and triggers
- Layered desktop application design with JavaFX, JDBC, DAO and service layers
- Scientific data modelling for bioinformatics
- Role-aware user interface design and Excel export

## Screenshots

### Peptide detail and target organisms

![Peptide detail](docs/images/peptide-detail.png)

### Read-only viewer role

![Viewer role](docs/images/viewer-role.png)

## Architecture

```mermaid
flowchart TD
    DRAMP["DRAMP"] --> ETL["Python ETL pipelines"]
    UniProt["UniProt"] --> ETL
    ETL --> PG["PostgreSQL<br/>20 tables and 2 views<br/>validation and maintenance triggers<br/>administrator / curator / viewer roles"]
    PG --> App["JavaFX desktop application<br/>model · DAO (JDBC) · service<br/>security · FXML controllers"]
```

The interface may disable actions that a role cannot perform, but that is only a usability aid. PostgreSQL privileges are the actual security boundary: a viewer connection cannot write to protected tables even outside the application.

See [Design decisions](docs/design-decisions.md) for the reasoning behind the database, ETL and application architecture.

## Repository structure

```text
app/        JavaFX desktop application (Maven)
database/   PostgreSQL schema and role definitions
etl/        Python extraction, transformation and loading scripts
docs/       Screenshots and additional documentation
```

## Requirements

- Java 17 or later
- Maven 3.8 or later
- PostgreSQL 13 or later
- Python 3.10 or later, only for running the ETL scripts

## Local setup

1. Create a local PostgreSQL database, replace every `CHANGE_ME` in `database/create_peptidos_db.sql` with strong, unique local passwords, and run that schema and role script.
2. Rebuild the dataset with the ETL scripts from DRAMP and UniProt.
3. Copy `app/src/main/resources/config/db.properties.example` to `app/src/main/resources/config/db.properties` and replace every `CHANGE_ME` with your local role passwords. The real `db.properties` is git-ignored; never commit it.
4. If you rebuild the dataset, set the `AMP_DB_PASSWORD` environment variable to the curator role password before running the ETL (`etl/config.py` reads it from the environment; no password is stored in code), download the required DRAMP source files into the local ETL data directory and run the ingestion and enrichment scripts in the documented order.
5. Build and launch the JavaFX application with Maven.

> No database dump is included in this repository. Create application users locally with strong, unique passwords and never commit database backups containing account data.
>
> Demo accounts, if provided for evaluation, should be created locally with temporary passwords and removed before any real deployment.

## Data sources

- **DRAMP** — Data Repository of Antimicrobial Peptides.
- **UniProt** — Universal Protein Knowledgebase.
- Additional enrichment may reference structural and publication records linked from the source data.

- Shi, G. et al. (2022). DRAMP 3.0: an enhanced comprehensive data repository of antimicrobial peptides. *Nucleic Acids Research*, 50(D1), D488–D496. https://doi.org/10.1093/nar/gkab651
- The UniProt Consortium (2023). UniProt: the Universal Protein Knowledgebase in 2023. *Nucleic Acids Research*, 51(D1), D523–D531. https://doi.org/10.1093/nar/gkac1052

Please cite the original data sources when reusing the integrated dataset.

## Current limitations and future work

- Add an audit table recording which application user made each change.
- Add automated tests for the ETL transformations, service-layer validation and role permissions.
- Extend ingestion to additional AMP repositories, such as APD.
- Add approximate sequence/name search using PostgreSQL trigram indexes.
- Move all secrets to environment variables or untracked local configuration.
- Consider a web/API version so curators do not need direct database connections.

## Author

**Dora Leonor Rodríguez Galpert**  
Computer Science undergraduate, Universidad Central “Marta Abreu” de Las Villas, Cuba.

Designed and implemented end to end as a second-year research and work-placement project.
