from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, func, UniqueConstraint

Base = declarative_base()

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True)
    platform = Column(String(64), index=True)     # 'reddit'
    external_id = Column(String(128), index=True) # reddit id
    author = Column(String(255))
    title = Column(Text)
    content = Column(Text)
    url = Column(Text)
    created_utc = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())
    __table_args__ = (UniqueConstraint('platform','external_id', name="uix_platform_external"),)

class Analysis(Base):
    __tablename__ = "analysis"
    id = Column(Integer, primary_key=True)
    post_id = Column(Integer, index=True)
    intent = Column(String(64))     # buying / complaint / review / comparison / other
    brands = Column(String(255))    # comma separated
    pain_points = Column(String(255))
    sentiment = Column(String(32))  # positive / neutral / negative
    score = Column(Float, default=0)
    created_at = Column(DateTime, server_default=func.now())

class EmailLog(Base):
    __tablename__ = "email_logs"
    id = Column(Integer, primary_key=True)
    subject = Column(String(255))
    to_addr = Column(String(255))
    ok = Column(Boolean, default=False)
    raw = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
