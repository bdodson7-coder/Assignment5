### Installing necessary packages:  
* `pip install fastapi`
* `pip install "uvicorn[standard]"`  
* `pip install sqlalchemy`  
* `pip install pymysql`
* `pip install pytest`
* `pip install pytest-mock`
* `pip install httpx`
* `pip install cryptography`

### Configure the database:
Set your MySQL password in the `DB_PASSWORD` environment variable. You can also
override `DB_HOST`, `DB_NAME`, `DB_PORT`, and `DB_USER` if needed.

`$env:DB_PASSWORD = "your-mysql-password"`

### Run the server:
`uvicorn api.main:app --reload`
### Test API by built-in docs:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
