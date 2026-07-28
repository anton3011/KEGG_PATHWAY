from bioservices import KEGG

k = KEGG()
result = k.get("map01100")
print(result)