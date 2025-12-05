-- schema.sql
-- NBA/ABA/BAA Basketball Stats Database Schema
-- Used in basketball-stats-engine project

-- Players (main entity with full CRUD)
CREATE TABLE players (
    player_id TEXT PRIMARY KEY,
    player TEXT NOT NULL,
    birth_date DATE,
    height_cm INTEGER,
    weight_kg INTEGER,
    colleges TEXT,
    debut_year INTEGER,
    final_year INTEGER
);

-- Teams (one row per team per season)
CREATE TABLE teams (
    season INTEGER,
    lg TEXT,
    team TEXT,
    abbreviation TEXT,
    playoffs BOOLEAN,
    PRIMARY KEY (abbreviation, season)
);

-- Player season statistics (main analytics table)
CREATE TABLE player_seasons (
    player_id TEXT REFERENCES players(player_id),
    season INTEGER,
    age INTEGER,
    team_abbrev TEXT,
    pos TEXT,
    g INTEGER,
    gs INTEGER,
    mp_per_game NUMERIC,
    pts_per_game NUMERIC,
    trb_per_game NUMERIC,
    ast_per_game NUMERIC,
    stl_per_game NUMERIC,
    blk_per_game NUMERIC,
    fg_percent NUMERIC,
    fg3_percent NUMERIC,
    ft_percent NUMERIC,
    PRIMARY KEY (player_id, season)
);

-- Player awards (bonus relationship)
CREATE TABLE awards (
    player_id TEXT REFERENCES players(player_id),
    season INTEGER,
    award TEXT,
    share NUMERIC,
    winner BOOLEAN
);

-- Indexes for performance (required by assignment)
CREATE INDEX idx_player_name ON players(player);
CREATE INDEX idx_season_team ON player_seasons(season, team_abbrev);
CREATE INDEX idx_pts_per_game ON player_seasons(pts_per_game DESC);