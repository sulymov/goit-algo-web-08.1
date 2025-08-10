import connect
import json
from models import Author, Quote

with open("authors.json", "r", encoding="utf-8") as f:
    data_from_authors = json.load(f)
    for record in data_from_authors:
        author = Author(
            fullname = record['fullname'], 
            born_date = record['born_date'], 
            born_location = record['born_location'], 
            description = record['description'])
        author.save()

with open("quotes.json", "r", encoding="utf-8") as f:
    data_from_quotes = json.load(f)
    for record in data_from_quotes:
        author = Author.objects(fullname=record['author']).first()
        if author:
            quote = Quote(
                tags=record['tags'],
                author=author,
                quote=record['quote']
            )
            quote.save()
