# 🏀 NBA Stats Engine  
**A Full-Stack Database & Analytics SDK for NBA Performance Insights**

The **NBA Stats Engine** is a production-style database system that transforms raw NBA datasets into a powerful, query-optimized analytics backend. Built with **PostgreSQL** and **Python**, this project demonstrates real-world database design, indexing strategies, transactional safety, and data access abstraction — going far beyond basic coursework.

From loading **10,000+ player-season records (2010–Present)** to executing complex analytical queries, this engine showcases how **solid data systems enable meaningful insights**.

> *Data-driven insights start with solid systems.*

---

## 📌 Project Highlights

- Designed a **clean, relational PostgreSQL schema** optimized for analytical workloads  
- Implemented **indexing strategies** for fast multi-table queries  
- Built a **Python Data Access Layer (DAL)** for safe, reusable database interaction  
- Enabled **advanced analytics queries** and **full CRUD operations** with transaction control  
- Structured as a **scalable backend SDK**, extensible to APIs, dashboards, or analytics platforms  

---

## 🧠 What This System Can Do

### 🔍 Advanced Analytics
- Retrieve **top scorers by points per game** for any season  
- Compute **career averages** for players using aggregation queries  
- Perform **human-readable player searches** by name  

### 🗂️ Robust Data Management
- Load and manage **10,000+ player-season records**
- Perform **Create, Read, Update, Delete (CRUD)** operations
- Ensure **ACID-compliant transactions** to maintain data integrity  

### ⚙️ Backend-Ready Architecture
- Reusable Python SDK for database access
- Clear separation between schema, data loading, and querying logic
- Designed for integration into analytics tools, dashboards, or services  

---

## 🗄️ Database Design

![ER Diagram](er_diagram.png)

**Relational schema overview** featuring:
- Normalized tables
- Foreign-key relationships
- Optimized indexes for analytical queries

This structure enables both **data integrity** and **query performance** at scale.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-----|-----------|
| Database | PostgreSQL |
| Backend | Python 3 |
| ORM / DB Access | SQLAlchemy |
| Data Processing | Pandas |
| Output Formatting | Tabulate |
| Configuration | python-dotenv |
| Version Control | Git & GitHub |

---

## 🚀 Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Muhammad-Ali-Musawir/basketball-stats-engine.git
cd basketball-stats-engine
```

### 2️⃣ Install dependencies
```bash
pip install pandas sqlalchemy psycopg2-binary python-dotenv tabulate
```

### 3️⃣ Set up PostgreSQL
- Install PostgreSQL
- Create a database named `nba`
- Run the schema file:
```bash
psql -d nba -f schema.sql
```

### 4️⃣ Configure environment variables
Create a `.env` file:
```bash
DB_URL=postgresql://postgres:your_password@localhost:5432/nba
```

### 5️⃣ Load the Data
Run the data loader script:
```bash
python loader.py
```

---

## ▶️ Usage

Launch the interactive CLI demo:

**Command:**
```bash
python app.py
```

### Available Options

- View top scorers for a selected season  
- Calculate a player’s career averages  
- Search players by name  
- Add, update, or delete player records  
- Exit the application  

The **Data Access Layer (dal.py)** can also be imported directly into other applications for custom analytics, APIs, or dashboards.

---

## 💼 Portfolio Value

This project demonstrates hands-on experience with:

- Relational database design & normalization  
- Query optimization using indexing  
- Backend system architecture  
- Transaction-safe CRUD operations  
- Large-scale dataset handling  
- Building reusable database SDKs  

### Ideal for Roles In:

- Backend Engineering  
- Data Engineering  
- Database Systems  
- Analytics & Sports Technology  

---

## 📈 Future Extensions

- REST API (FastAPI / Flask)  
- Web-based analytics dashboard  
- Advanced player comparison analytics  
- Integration with ML models for performance prediction  

---

## 📄 License

This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute this project with proper attribution.

See the [LICENSE](LICENSE) file for full details.
