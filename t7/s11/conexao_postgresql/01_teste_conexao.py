# pip install psycopg2-binary
import psycopg2
from config import DB_CONFIG

# Cria conexão com o banco padrão Postgres
conexao = psycopg2.connect(
    host = DB_CONFIG["host"],
    database = DB_CONFIG["database"],
    user = DB_CONFIG["user"],
    password = DB_CONFIG["password"],
    port = DB_CONFIG["port"]
)