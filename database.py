

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-94ff6d66a2ff4b7e90aff74e145f2691-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY0ODg2NzksInAiOnsicm9hIjp7Im5zIjpbIjM5NzE2NGQwLTVhZDItNGJkOS05Mjc1LTE3OGQ1NzI3NDcwYiJdfSwicnciOnsibnMiOlsiMzk3MTY0ZDAtNWFkMi00YmQ5LTkyNzUtMTc4ZDU3Mjc0NzBiIl19fSwicmlkIjoiN2MyYjBmYzItY2FjYS00NjA2LTliMjQtZTZkZjYwMzU5OThhIn0.tVjHV6IBZ7YebgYS6HBbvXaFJq7N3MWrcGXj-2xa6_hVBT0ftoTO4rARe2u1-dvvurN3mdJgDgb5tVrg1wsgBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

