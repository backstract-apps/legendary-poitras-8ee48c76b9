

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-35263001474c4401a75b3602a0ec312a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA3NTU5MjMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5ZDUyLWY2MDEtNzkwNi05MTA1LWUxZTBhODY3Y2NjZiJdfSwicnciOnsibnMiOlsiMDE5ZTlkNTItZjYwMS03OTA2LTkxMDUtZTFlMGE4NjdjY2NmIl19fSwicmlkIjoiOGY2ZWNlN2QtYjU0NC00ODc4LTg1ZmQtZDk0NjhjZTVhMWFiIn0.nYR3z31dXXbwkHRewEqL4euNJ1yIFnewJAs63P_dljGI8941PhyR9MGcH9CNtXL0k-clV9zNO4bLRShMpCnzAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

