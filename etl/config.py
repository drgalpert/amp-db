"""
config.py — Configuración centralizada del pipeline ETL de péptidos.
Ajusta DB_CONFIG con tus credenciales antes de ejecutar.
"""

import os

# ── Conexión a PostgreSQL ───────────────────────────────────────────────
# The password is read from the AMP_DB_PASSWORD environment variable;
# set it in your environment before running the ETL. Never commit it.
DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "dbname":   "peptidos_db",
    "user":     "curador",        # rol con INSERT/UPDATE
    "password": os.environ.get("AMP_DB_PASSWORD", ""),
}

# ── URLs de APIs públicas ────────────────────────────────────────────────
DRAMP_BASE   = "http://dramp.cpu-bioinfor.org/downloads/"
APD_BASE     = "https://aps.unmc.edu/AP/database/query_download.php"
UNIPROT_API  = "https://rest.uniprot.org/uniprotkb/search"
STARPEP_API  = "http://mobiosd-hub.com/starpep/webservices/"   # REST disponible
NCBI_EUTILS  = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

# ── Parámetros generales ─────────────────────────────────────────────────
REQUEST_TIMEOUT = 30        # segundos
MAX_RETRIES     = 3
RETRY_DELAY     = 2         # segundos entre reintentos
BATCH_SIZE      = 200       # filas por INSERT batch
LOG_LEVEL       = "INFO"    # DEBUG | INFO | WARNING | ERROR

# ── Prioridades de fuentes (menor = más confiable) ───────────────────────
SOURCE_PRIORITY = {
    "UniProt":     1,
    "DRAMP":       2,
    "APD":         3,
    "StarPep":     4,
    "PeptideAtlas": 2,
}
