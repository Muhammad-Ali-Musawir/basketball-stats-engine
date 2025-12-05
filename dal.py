# dal.py — NBA Stats DAL
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker
from tabulate import tabulate

load_dotenv()

DB_URL = os.getenv('DB_URL', 'postgresql://postgres:root@localhost:5432/nba')
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)

def get_session():
    return Session()

# Featured Query 1: Top 10 players by points (PPG) in a season (join players + seasons)
def top_players_by_ws(season):
    with get_session() as session:
        result = session.execute(text("""
            SELECT p.player, ps.team_abbrev, ps.pos, ps.age, ps.pts_per_game, ps.trb_per_game, ps.ast_per_game, ps.pts_per_game as ppg
            FROM player_seasons ps
            JOIN players p ON ps.player_id = p.player_id
            WHERE ps.season = :season
            ORDER BY ps.pts_per_game DESC
            LIMIT 10
        """), {'season': season})
        rows = result.fetchall()
        headers = ['Player', 'Team', 'Pos', 'Age', 'PPG', 'RPG', 'APG', 'Total PPG']
        return tabulate(rows, headers, tablefmt="grid")

# Featured Query 2: Career average PPG for a player (grouped aggregate)
def career_average_ppg(player_id):
    with get_session() as session:
        result = session.execute(text("""
            SELECT AVG(ps.pts_per_game) AS avg_ppg
            FROM player_seasons ps
            WHERE ps.player_id = :player_id
        """), {'player_id': player_id})
        row = result.fetchone()
        return row[0] if row else None

# CRUD for Players entity (full cycle with transaction)
def create_player(player_id, player, birth_date, height_cm, weight_kg, colleges, debut_year, final_year):
    with get_session() as session:
        try:
            session.execute(text("""
                INSERT INTO players (player_id, player, birth_date, height_cm, weight_kg, colleges, debut_year, final_year)
                VALUES (:player_id, :player, :birth_date, :height_cm, :weight_kg, :colleges, :debut_year, :final_year)
            """), {
                'player_id': player_id,
                'player': player,
                'birth_date': birth_date,
                'height_cm': height_cm,
                'weight_kg': weight_kg,
                'colleges': colleges,
                'debut_year': debut_year,
                'final_year': final_year
            })
            session.commit()
            return "Player created"
        except SQLAlchemyError as e:
            session.rollback()
            return str(e)

def search_player_by_name(name):
    with get_session() as session:
        result = session.execute(text("""
            SELECT player_id, player, birth_date
            FROM players
            WHERE player ILIKE :name
            LIMIT 5
        """), {'name': f"%{name}%"})
        return result.fetchall()

def get_player_by_id(player_id):
    with get_session() as session:
        result = session.execute(text("""
            SELECT * FROM players WHERE player_id = :player_id
        """), {'player_id': player_id})
        return result.fetchone()

def update_player(player_id, **kwargs):
    with get_session() as session:
        try:
            updates = ', '.join([f"{k} = :{k}" for k in kwargs])
            session.execute(text(f"""
                UPDATE players
                SET {updates}
                WHERE player_id = :player_id
            """), {'player_id': player_id, **kwargs})
            session.commit()
            return "Player updated"
        except SQLAlchemyError as e:
            session.rollback()
            return str(e)

def delete_player(player_id):
    with get_session() as session:
        try:
            session.execute(text("""
                DELETE FROM players WHERE player_id = :player_id
            """), {'player_id': player_id})
            session.commit()
            return "Player deleted"
        except SQLAlchemyError as e:
            session.rollback()
            return str(e)

# Helper function: Get team abbreviation by name
def get_team_abbrev(team_name):
    with get_session() as session:
        result = session.execute(text("""
            SELECT abbreviation FROM teams WHERE team ILIKE :name LIMIT 1
        """), {'name': f"%{team_name}%"})
        return result.fetchone()[0] if result.fetchone() else None

print("DAL loaded!")