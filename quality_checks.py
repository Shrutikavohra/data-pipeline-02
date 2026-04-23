from sqlalchemy import create_engine, text

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")

def run_checks():
    conn = engine.connect()

    # Duplicate check
    result = conn.execute(text("SELECT COUNT(*) - COUNT(DISTINCT user_id) FROM dim_users;"))
    if result.fetchone()[0] != 0:
        raise Exception("❌ Duplicate user_id found")

    # Null check
    result = conn.execute(text("SELECT COUNT(*) FROM fact_events WHERE user_id IS NULL;"))
    if result.fetchone()[0] > 0:
        raise Exception("❌ NULL user_id found")

    print("✅ Data quality checks passed")

    conn.close()