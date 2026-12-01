
book1 = ("To Kill a Mockingbird", "Harper Lee", 1960)

shelfs = {
    "living_room": [],
    "office": []
}

# Place book1 on the living room shelf
shelfs["office"].append(book1)

# move the book
shelfs["office"].remove(book1)
shelfs["living_room"].append(book1)

print(shelfs)


