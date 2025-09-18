from sqlalchemy.engine import Engine
from .connection import db_connection_handler

def test_connect_to_db():
    assert db_connection_handler.get_engine() is None

    db_connection_handler.connect_to_db()
    db_engie = db_connection_handler.get_engine()

    assert db_engie is not None
    assert isinstance(db_engie, Engine)

