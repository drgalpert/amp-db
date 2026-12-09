# Design decisions

This document explains the main technical choices behind the Antimicrobial Peptide Manager and the trade-offs they involve.

## Enforce permissions in PostgreSQL

Administrator, curator and viewer permissions are defined as PostgreSQL roles. The JavaFX interface disables unavailable actions for usability, but the database engine is the security boundary. A viewer therefore cannot write to protected tables through another client either.

A separate technical login role is used only to authenticate application users before their business role is known. This avoids granting business privileges to the authentication step.

## Validate in two layers

Peptide sequences are validated in the Java service layer for immediate feedback and again by PostgreSQL triggers for data integrity. The duplication is deliberate defence in depth: the service improves the user experience, while the database protects the data if another application connects directly.

Triggers also calculate sequence length and maintain the last-update timestamp, keeping derived values consistent regardless of the client used.

## Model related data explicitly

The schema contains 20 tables and 2 views. The peptide is the central entity; structure and clinical stability are modelled as related entities, while target organisms, post-translational modifications, activities, publications and data sources use catalogue and junction tables where many-to-many relationships are required.

Views aggregate alternative names, source organisms and biological activity for the main list, so read-only users can see enriched information without opening the editing form.

## Integrate sources with ETL

Python pipelines extract, transform and load data from DRAMP and UniProt into the relational schema. Keeping integration outside the desktop application separates data curation and source-specific transformations from interactive querying and editing.

## Organise the desktop application in layers

The JavaFX application separates model, DAO, service, security and controller responsibilities. DAO classes isolate JDBC/SQL access, services apply business validation, and FXML controllers manage presentation.

Each tab in the nine-tab peptide detail form follows the same load/save pattern and buffers related changes until the user confirms the complete form. This avoids leaving a peptide half-saved when the window is closed without confirmation.

## Prefer logical deactivation

Peptides are deactivated with an active flag instead of being physically deleted. This preserves their related history while removing them from ordinary queries.

## Known limitations

- Business roles are shared, so an audit table is still needed to identify which application user made each change.
- Automated tests for ETL transformations, validation and role permissions remain future work.
- Secrets should be supplied through environment variables or untracked local configuration.
- Additional AMP sources, approximate search and a possible web/API version are future extensions.
