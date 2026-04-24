print("Program starting")
print("Program initializing")

-- Authors table
CREATE TABLE Autors (
    id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
);

-- Books table
CREATE TABLE Books (
    id        INTEGER PRIMARY KEY,
    title     TEXT,
    author_id INTEGER,
    FOREIGN KEY (author_id) REFERENCES Authors(id)
);





