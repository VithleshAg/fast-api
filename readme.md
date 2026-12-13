<!-- Run below commands in terminal -->
python3 -m venv myenv
source myenv/bin/activate
pip install fastapi uvicorn
pip list

<!-- 
- Fastapi is web framework
- Uvicorn is web server
-->

<!-- Crreate a new file main.py and write your code. After saving it run below command in terminal -->
uvicorn main:app --reload


<!-- For using PostgresSql as RDBMS, we needed:
- sqlalchemy: an open-source Python SQL toolkit and Object-Relational Mapper (ORM) that allows developers to interact with relational databases using Python code instead of writing raw SQL queries

- psycopg2: a popular PostgreSQL database adapter for Python that lets your Python code connect to and run SQL queries on a PostgreSQL database -->

pip install sqlalchemy psycopg2-binary