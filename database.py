from sqlalchemy import create_engine, MetaData, Table, Column, Integer, Float, String

DATABASE_URL = "mysql+pymysql://root:@localhost/loanrisk"

engine = create_engine(DATABASE_URL)
metadata = MetaData()

loans = Table(
    "loans",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("income", Float),
    Column("credit_score", Float),
    Column("loan_amount", Float),
    Column("dti", Float),
    Column("risk", String(50)),
    Column("probability", Float),
    Column("status", String(50), default="Pending")
)

metadata.create_all(engine)
