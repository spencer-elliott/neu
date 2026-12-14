# BINF6200
# Final Project - Taxonomy Browser Application
# API
# By Spencer Elliott

# API for the taxonomy database.

from fastapi import FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select

# database.py rebuilds the database as soon as it is imported, so instead of
# importing it, the same two tables are described again here.
# (create_all is never called, so this file never changes database.db.)
class Taxon(SQLModel, table=True):
    id: int = Field(primary_key=True)
    parent_id: int = Field(foreign_key="taxon.id", index=True)
    rank: str

class TaxonName(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    unique_name: str | None = Field(default=None)
    name_class: str
    taxon_id: int = Field(foreign_key="taxon.id")

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url)

app = FastAPI()

# Details for one taxon: rank, parent, names, and children
@app.get("/taxa")
def get_taxon(tax_id: int):
    with Session(engine) as session:
        taxon = session.get(Taxon, tax_id)
        if taxon is None:
            raise HTTPException(status_code=404, detail="Taxon not found")

        # The root taxon (id 1) is its own parent, so report it as having none
        parent_tax_id = taxon.parent_id
        if parent_tax_id == taxon.id:
            parent_tax_id = None

        names = session.exec(select(TaxonName).where(TaxonName.taxon_id == tax_id)).all()
        name_list = []
        for n in names:
            name_list.append({
                "name_txt": n.name,
                "name_class": n.name_class,
                "is_scientific": n.name_class == "scientific name",
            })

        children = session.exec(
            select(Taxon).where(Taxon.parent_id == tax_id, Taxon.id != tax_id)
        ).all()
        child_list = []
        for c in children:
            child_list.append({"tax_id": c.id, "rank": c.rank})

        return {
            "tax_id": taxon.id,
            "rank": taxon.rank,
            "parent_tax_id": parent_tax_id,
            "names": name_list,
            "children": child_list,
        }


# Paginated search of taxon names
@app.get("/search")
def search(keyword: str, mode: str = "contains", page: int = 1, per_page: int = 10):
    if mode == "contains":
        condition = TaxonName.name.contains(keyword)
    elif mode == "starts with":
        condition = TaxonName.name.startswith(keyword)
    elif mode == "ends with":
        condition = TaxonName.name.endswith(keyword)
    else:
        raise HTTPException(status_code=400, detail="mode must be contains, starts with, or ends with")

    if page < 1 or per_page < 1:
        raise HTTPException(status_code=400, detail="page and per_page must be at least 1")

    with Session(engine) as session:
        total_count = len(session.exec(select(TaxonName).where(condition)).all())

        rows = session.exec(
            select(TaxonName)
            .where(condition)
            .order_by(TaxonName.taxon_id, TaxonName.name)
            .offset((page - 1) * per_page)
            .limit(per_page)
        ).all()

        results = []
        for r in rows:
            results.append({"tax_id": r.taxon_id, "name_txt": r.name, "name_class": r.name_class})

        return {
            "results": results,
            "total_count": total_count,
            "page": page,
            "per_page": per_page,
            "prev_page": page > 1,
            "next_page": page * per_page < total_count,
        }
