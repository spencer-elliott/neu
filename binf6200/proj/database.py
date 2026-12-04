# BINF6200
# Final Project - Taxonomy Browser Application
# Database
# By Spencer Elliott

# Creates a database schema to store taxonomy data.
# Then, populates the database with data from provided taxonomy files.

from sqlmodel import Field, SQLModel, create_engine

class Taxon(SQLModel, table=True):
    # taxon ID, parent taxon ID, rank
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None

class TaxonName(SQLModel, table=True):
    # scientific name, synonyms
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None
