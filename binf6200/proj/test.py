# Testing parsing the small_nodes.dmp file

with open("small_nodes.dmp") as f:
    for line in f:
        taxon_id, parent_id, rank = line.rstrip("\t|\n").split("\t|\t")
        print(int(taxon_id), int(parent_id), rank)
