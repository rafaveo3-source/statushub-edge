from app.database.connection import get_connection


def create_schema() -> None:
    """
    Cria todas as tabelas necessárias da aplicação.

    Nesta Sprint criaremos apenas a tabela matches.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS matches (

            event_id INTEGER PRIMARY KEY,

            status TEXT,

            kickoff INTEGER,

            league_id INTEGER,
            league_name TEXT,

            country_id INTEGER,
            country_name TEXT,

            home_team_id INTEGER,
            home_team_name TEXT,

            away_team_id INTEGER,
            away_team_name TEXT,

            has_odds INTEGER,

            has_lineup INTEGER,

            lineup_type TEXT,

            raw_json TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()

    conn.close()