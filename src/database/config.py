import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Intentamos cargar el archivo .env
load_dotenv()

# Intentamos sacar el link del archivo
link_del_env = os.getenv("DATABASE_URL")

# SI EL ARCHIVO FALLA, USAMOS EL LINK MANUAL (EL QUE ME PASASTE)
# Esto asegura que tu FRONTEND nunca se quede sin conexión
LINK_RESPALDO = "postgresql://neondb_owner:npg_ck6EGbnR8XPw@ep-billowing-rice-adf95yx8-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require"

DATABASE_URL = link_del_env if link_del_env else LINK_RESPALDO

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
    connect_args={"sslmode": "require"}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()