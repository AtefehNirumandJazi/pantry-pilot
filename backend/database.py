import os
import logging
import re
from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy import create_engine, event, inspect as sa_inspect
from sqlalchemy.orm import sessionmaker
from sql_alchemy import Base, _configure_sqlite_engine

logger = logging.getLogger(__name__)

############################################
#
#   Initialize the database
#
############################################

# What differs between an existing database and the model, in one line with what to do; None when
# nothing does. main_api.py repeats it in the answers to requests that fail in the database.
SCHEMA_MISMATCH = None


def schema_mismatch(engine):
    """How the tables the database already has differ from the model's, with what to do; None when they agree.

    ``create_all`` adds missing tables and never alters one. After the model changed, a database made
    from the earlier model lacks the new columns (every request on that table fails) or still requires
    a column the model dropped (every insert fails). Column types are not compared. Nothing is changed
    here: the data is yours to migrate or to delete.
    """
    inspector = sa_inspect(engine)
    differences = []
    for table in Base.metadata.sorted_tables:
        if not inspector.has_table(table.name):
            continue
        existing = {column["name"]: column for column in inspector.get_columns(table.name)}
        differences += [f"table {table.name} lacks column {column.name}"
                        for column in table.columns if column.name not in existing]
        differences += [f"table {table.name} still requires column {name}"
                        for name, column in existing.items()
                        if name not in table.columns and not column["nullable"]
                        and column.get("default") is None and not column.get("primary_key")]
    if not differences:
        return None
    # The answers to failed requests repeat this line: it names the file or the database, never
    # the host or the credentials of DATABASE_URL.
    if engine.url.get_backend_name() == "sqlite" and engine.url.database:
        name = engine.url.database
        remedy = f"delete the file {name} to start with an empty database (its data is lost)"
    else:
        name = f"{engine.url.get_backend_name()} database {engine.url.database or ''}".rstrip()
        remedy = "drop those tables to have them created again (their data is lost)"
    return (f"The {'database ' if name == engine.url.database else ''}{name} was created from an earlier "
            f"version of the model: {'; '.join(differences)}. Existing tables are never altered: "
            f"{remedy}, or alter them to match sql_alchemy.py, or set DATABASE_URL to another database, "
            "then start the app again.")


def init_db():
    global SCHEMA_MISMATCH
    SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/Class_Diagram.db")
    # check_same_thread is a SQLite-only argument; do not pass it to other drivers
    connect_args = {"check_same_thread": False} if SQLALCHEMY_DATABASE_URL.startswith("sqlite") else {}
    if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
        # Folder for the default local SQLite database; other DBMS need no local directory
        os.makedirs("data", exist_ok=True)
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args=connect_args,
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True,
        echo=False
    )
    _configure_sqlite_engine(engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    SCHEMA_MISMATCH = schema_mismatch(engine)
    if SCHEMA_MISMATCH:
        logger.error(SCHEMA_MISMATCH)
    Base.metadata.create_all(bind=engine)
    return SessionLocal

# Initialize database session
SessionLocal = init_db()


@event.listens_for(SessionLocal, "before_flush")
def _related_records_of_new_records(session, flush_context, instances):
    """Let a hand-written rule on a record being created (a ``before_insert`` listener in
    extensions.py) read the record a to-one end names. The create routes set the foreign key
    (``booking.room_id``); SQLAlchemy loads ``booking.room`` from it only once the record is
    stored, so until then it read as None and a rule on it was skipped. Loaded when read."""
    for record in session.new:
        session.enable_relationship_loading(record)


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as exc:
        db.rollback()
        # A 4xx answer is the client's mistake, not a failure of the server.
        client_error = isinstance(exc, RequestValidationError) or (
            isinstance(exc, HTTPException) and exc.status_code < 500)
        if not client_error:
            logger.error("Database session rollback due to exception")
        raise
    finally:
        db.close()


def integrity_error_detail(exc) -> str:
    """What a constraint violation tells the client.

    A duplicate value or a broken reference gets a sentence, naming the class
    and field when the driver names them. Any other violation keeps the first
    line of the driver's text, which classifies it ("NOT NULL constraint
    failed: book.title"). PostgreSQL's DETAIL line and those after it can
    carry the values of the rejected row, in any language.
    """
    driver_text = str(getattr(exc, "orig", exc))
    lowered = driver_text.lower()
    if any(phrase in lowered for phrase in ("unique constraint", "duplicate key", "duplicate entry")):
        class_names = {mapper.local_table.name: mapper.class_.__name__ for mapper in Base.registry.mappers}
        fields = [
            (class_names.get(table.name, table.name), column.name)
            for table in Base.metadata.tables.values()
            for column in table.columns
            if re.search(rf"(?<![\w.]){re.escape(table.name)}\.{re.escape(column.name)}(?!\w)", driver_text)
            or f'"{table.name}_{column.name}_key"' in driver_text
        ]
        if len(fields) == 1:
            return f"{fields[0][0]} with this {fields[0][1]} already exists"
        return "A record with the same values already exists"
    if "foreign key constraint" in lowered:
        return "The record refers to a record that does not exist, or another record still refers to it"
    return re.split(r"\n|\s*DETAIL:", driver_text, maxsplit=1)[0]
