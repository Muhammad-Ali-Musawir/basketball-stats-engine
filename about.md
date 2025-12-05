# Basketball Stats Engine

A complete PostgreSQL-based analytics backend for historical NBA/ABA/BAA data (1947–present).

**Dataset**: https://www.kaggle.com/datasets/sumitrodatta/nba-aba-baa-stats  
**Application**: NBA Stats Hub — analytics tool for fans, scouts, and coaches  
**Why relational?** Rich relationships (players ↔ seasons ↔ teams), complex aggregates, ACID transactions for CRUD.

**Features**:
- Full CRUD on players
- Top players by stats
- Career averages
- Fast indexes on season/team
- Clean CLI demo

Ready for web frontend or API!