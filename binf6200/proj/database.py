# BINF6200
# Final Project - Taxonomy Browser Application
# Database
# By Spencer Elliott

# Creates a database schema to store taxonomy data.
# Then, populates the database with data from provided taxonomy files.

from sqlmodel import Field, Session, SQLModel, create_engine
import os

# Parse the taxon file
taxon_list = []
with open("small_nodes.dmp") as f:
    for line in f:
        id, parent_id, rank = line.rstrip("\t|\n").split("\t|\t")
        taxon_list.append([int(id), int(parent_id), rank])

# Parse the taxon name file
taxon_name_list = []
with open("small_names.dmp") as f:
    for line in f:
        taxon_id, name, unique_name, name_class = line.rstrip("\t|\n").split("\t|\t")
        taxon_name_list.append([name, unique_name, name_class, int(taxon_id)])

# Remove the database if it already exists
if os.path.exists("database.db"):
    os.remove("database.db")

# Create the taxon database
class Taxon(SQLModel, table=True):
    # taxon ID, parent taxon ID, rank
    id: int = Field(primary_key=True)
    parent_id: int = Field(foreign_key="taxon.id", index=True)
    rank: str

# Create the taxon name database
class TaxonName(SQLModel, table=True):
    # scientific name, synonyms
    id: int | None = Field(default=None, primary_key=True)
    name: str
    unique_name: str | None = Field(default=None)
    name_class: str
    taxon_id: int = Field(foreign_key="taxon.id")

# File name and address for the database
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# Create the engine
engine = create_engine(sqlite_url, echo=True)

# Build both tables using the engine
def create_db_and_tables():  
    SQLModel.metadata.create_all(engine)

# Function to populate the database of taxons
def create_taxons():
    session = Session(engine)
    for taxon in taxon_list:
        new_taxon = Taxon(id=taxon[0], parent_id=taxon[1], rank=taxon[2])
        session.add(new_taxon)
    session.commit()
    session.close()

# Function to populate the database of taxon names
def create_taxon_names():
    session = Session(engine)
    for taxon_name in taxon_name_list:
        new_taxon_name = TaxonName(name=taxon_name[0], unique_name=taxon_name[1], name_class=taxon_name[2], taxon_id=taxon_name[3])
        session.add(new_taxon_name)
    session.commit()
    session.close()


# Main function
def main():
    create_db_and_tables()
    create_taxons()
    create_taxon_names()

# Run the main function when this script is run
if __name__ == "__main__":  
    main()
