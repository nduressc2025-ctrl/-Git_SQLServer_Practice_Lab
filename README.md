# Git + SQL Server Practice Lab

A deliberately small Flask + HTML/CSS/JS + SQL Server project for practising Git workflows and database schema migrations.

## 1. Requirements

- Python 3.10+
- Git
- VS Code
- SQL Server Developer/Express or another development SQL Server
- SSMS
- Microsoft ODBC Driver 18 for SQL Server

Use a local practice database only. Do not run these exercises against production.

## 2. Create the database

Open SSMS and execute these scripts in order:

1. `sql/00_create_database.sql`
2. `sql/01_initial_schema_up.sql`

Optional: add sample rows:

```sql
USE GitDbPractice;
INSERT dbo.Products (ProductName, Price)
VALUES (N'Test Shoes', 2500.00), (N'Test Bag', 1800.00);
```

## 3. Set up the Python app

Open this folder in VS Code terminal:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt and run:

```cmd
.venv\Scripts\activate.bat
```

Default connection in `app.py` assumes:
- SQL Server instance: `localhost`
- Database: `GitDbPractice`
- Windows Authentication

Change `DB_CONNECTION` in your environment or edit `get_connection()` if your server/instance differs. For example, SQL Express may use `SERVER=localhost\\SQLEXPRESS;`. Do not commit passwords or secrets.

Run:

```powershell
python app.py
```

Open `http://127.0.0.1:5000`.

## 4. Learn database migrations

A migration is a change to an existing database. The `up` script applies it; the matching `down` script reverses it.

Starting from migration 1:

1. Run `sql/02_add_category_up.sql` in SSMS.
2. Run `sql/04_inspect_schema.sql`. You should see `Category` and migration 2.
3. Run `sql/03_add_stock_table_up.sql`.
4. Inspect again. You should see `StockMovements` and migration 3.
5. To return to migration 2, run `sql/03_add_stock_table_down.sql`.
6. To return to migration 1, run `sql/02_add_category_down.sql`.

Important:
- Running an old `CREATE TABLE` script does not remove newer columns/tables.
- The `down` scripts explicitly reverse schema changes.
- Dropping a table/column deletes data stored there. Back up first and inspect dependencies.
- Execute rollback scripts in reverse order: newest migration first.
- `SchemaMigrations` is a teaching ledger, not a full migration framework. In a real project, use a migration tool and never edit applied migration history casually.

## 5. Git practice exercise

Initialize Git:

```bash
git init
git add .
git commit -m "Initial working product app and database schema"
git branch -M main
```

Create a feature branch:

```bash
git switch -c feature/product-category
```

Now apply database migration 2 in SSMS:
- Run `sql/02_add_category_up.sql`.

Modify the app to display/use Category if you want an additional coding exercise. Then:

```bash
git add .
git commit -m "Add product category"
```

Create another branch and commit:

```bash
git switch -c feature/stock-tracking
```

Run `sql/03_add_stock_table_up.sql`, then add a small stock-tracking feature or simply commit a README note describing it:

```bash
git add .
git commit -m "Add stock tracking schema"
```

## 6. Practise reverting a bad code commit

Make an intentionally harmless code change, such as changing the page heading in `static/index.html`, then commit it:

```bash
git add .
git commit -m "Change heading - practice bad commit"
```

If that commit has been pushed/shared, reverse it with:

```bash
git revert HEAD
```

If it is only local and you intentionally want to move the branch pointer back one commit:

```bash
git reset --hard HEAD~1
```

`reset --hard` discards uncommitted work. Prefer `revert` for shared history.

## 7. Practise database rollback separately

If migration 3 has been applied and you decide it was problematic:

1. Back up `GitDbPractice`.
2. Run `sql/03_add_stock_table_down.sql` in SSMS.
3. Run `sql/04_inspect_schema.sql`.
4. Confirm migration 3 and `StockMovements` are gone.
5. Keep the migration scripts in Git history. Do not delete an already-applied migration just to make the database go backwards.

The Git revert and SQL rollback are separate actions. Reverting code does not change SQL Server.

## 8. Suggested practice challenge

Try this sequence without looking at the instructions:

- Commit A: working app + Products table.
- Commit B: add Category column and update UI.
- Commit C: add StockMovements table.
- Commit D: introduce a harmless UI bug.
- Revert Commit D.
- Decide Commit C is also unwanted.
- Roll back migration 3 using its `down` script.
- Revert the code commit for feature C.
- Verify the app still works and inspect the database schema.

Your goal is to finish with the code and database both at the state represented by Commit B / migration 2.
