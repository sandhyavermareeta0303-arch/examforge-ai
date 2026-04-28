from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.db.session import SessionLocal, create_db_and_tables
from app.utils.seed import seed_demo_catalog


def main() -> None:
    create_db_and_tables()
    with SessionLocal() as session:
        seed_demo_catalog(session)


if __name__ == "__main__":
    main()
