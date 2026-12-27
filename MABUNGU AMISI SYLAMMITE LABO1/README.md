# LAB-01 · UPL Mining Data Platform

Configuration et validation d'une infrastructure Data Engineering.
SYLAMMITE MABUNGU, Université Protestante de Lubumbashi.

## Contenu du dépôt

```
SYLAMMITE_MABUNGU_AMISI_LAB01/
├── Rapport_LAB01.pdf
├── Screenshots/            
├── Scripts/
│   ├── test_minio.py
│   ├── test_sqlserver.py
│   ├── infrastructure_test.py
│   └── sql/
│       ├── 01_create_database.sql
│       └── 02_create_login_upl_etl.sql
├── requirements.txt
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Prérequis

| Machine | Éléments |
|---|---|
| Ubuntu Server | Python 3, Docker et Docker Compose, ODBC Driver 18, `unixodbc-dev`, Java 17 ou 21 |
| Windows | SQL Server 2022, TCP/IP actif sur le port 1433, authentification mixte |

Les deux machines communiquent par le réseau VMware VMnet8.

## 1. Environnement Python (Ubuntu)

```bash
python3 -m venv .venv
source .venv/bin/activate
mkdir -p ~/pip-tmp
TMPDIR=~/pip-tmp python -m pip install -r requirements.txt
cp .env.example .env
chmod 600 .env
nano .env
```

`TMPDIR` évite de saturer `/tmp` pendant la construction de PySpark.

## 2. MinIO (Ubuntu)

```bash
docker compose up -d
docker compose ps
```

Créer ensuite les buckets `upl-bronze`, `upl-silver` et `upl-gold` dans la console, sur le port 9001.

## 3. SQL Server (PowerShell, Windows)

```powershell
sqlcmd -S localhost -E -i Scripts\sql\01_create_database.sql
$env:UPL_ETL_PASSWORD = Read-Host "Mot de passe upl_etl"
sqlcmd -S localhost -E -i Scripts\sql\02_create_login_upl_etl.sql
Remove-Item Env:UPL_ETL_PASSWORD
```

## 4. Tests (Ubuntu)

```bash
python Scripts/test_minio.py
python Scripts/test_sqlserver.py
python Scripts/infrastructure_test.py
```

## Sécurité

Le fichier `.env` n'est jamais publié : `.gitignore` l'exclut. Seul `.env.example`, sans secret, est suivi par Git.
