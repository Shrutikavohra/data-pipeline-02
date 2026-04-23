from ingestion import load
from quality_checks import run_checks
from sqlalchemy import create_engine, text

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")

def transform():
    with open("transform.sql") as f:
        sql = f.read()

    conn = engine.connect()

    for statement in sql.split(";"):
        if statement.strip():
            conn.execute(text(statement))

    conn.commit()
    conn.close()

    print("✅ Transformation completed")

def pipeline():
    print("🚀 Running pipeline...")

    load()
    transform()
    run_checks()

    print("🎉 Pipeline finished successfully")

if __name__ == "__main__":
    pipeline()