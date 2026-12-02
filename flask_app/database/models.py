from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Mapped, mapped_column

url = "postgresql+psycopg2://rusccp_db_33115010:bla-bla-bla"
engine = create_engine(
    url,
    echo=False,
)
Session = sessionmaker(bind=engine)
session = Session()


class Base(DeclarativeBase):
    pass


class ItemFe(Base):
    __tablename__ = "itemfe"

    id: Mapped[int] = mapped_column(primary_key=True)
    item: Mapped[str] = mapped_column(String(18), nullable=False)
    mgb: Mapped[int] = mapped_column(nullable=False)
    subsys: Mapped[int] = mapped_column(nullable=False)
    descr: Mapped[str] = mapped_column(String(200), nullable=False)
    bundle_qty: Mapped[int] = mapped_column(nullable=False)
    orig_supp: Mapped[str] = mapped_column(String(12), nullable=False)
    supp_name: Mapped[str] = mapped_column(String(200), nullable=False)


def init_db():
    Base.metadata.create_all(bind=engine)
