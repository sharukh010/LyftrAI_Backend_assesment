import sqlite3 
from datetime import datetime 
from app.models import get_connection 

class DuplicateMessageError(Exception):
    pass 

def insert_message(
        message_id: str,
        from_msisdn: str, 
        to_msisdn: str, 
        ts: str, 
        text: str | None, 
): 
    conn = get_connection() 
    cur = conn.cursor() 

    try: 
        cur.execute(
            """
            INSERT INTO messages (
                message_id,
                from_msisdn,
                to_msisdn,
                ts,
                text,
                create_at
            )
            VALUES (?,?,?,?,?,?)
            """,
            (
                message_id,
                from_msisdn,
                to_msisdn,
                ts,
                text,
                datetime.utcnow().isoformat()+"Z"
            ),
        )
        conn.commit() 
    except sqlite3.IntegrityError:
        raise DuplicateMessageError() 
    finally:
        conn.close()