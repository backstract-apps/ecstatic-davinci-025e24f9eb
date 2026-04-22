

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-838d9b31a3044cdeb8b230ef975a690c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY4MzkzMTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiM2UwLTM2MDEtNzIwMy1iZGVmLWI4OTBiNTI0NzE2NiJdfSwicnciOnsibnMiOlsiMDE5ZGIzZTAtMzYwMS03MjAzLWJkZWYtYjg5MGI1MjQ3MTY2Il19fSwicmlkIjoiOGIwYWYwMDMtZjdjNi00NDU5LTkyYjQtMjAwZWQ2MzFkZWIyIn0.IQv0VrIKuEmoGife9pU3naL75satLp3Rd6jye4J748C6vdOR-_PB_7TMMcsfP5RFcbwq95QIPL1drchmgMjdAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

