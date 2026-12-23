CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
    UNIQUE(name, type)
);
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY,

    type TEXT NOT NULL
        CHECK (type IN ('income', 'expense')),

    amount INTEGER NOT NULL
        CHECK (amount > 0),

    category_id INTEGER NOT NULL,

    date TEXT NOT NULL,

    description TEXT DEFAULT '',

    FOREIGN KEY (category_id)
        REFERENCES categories(id)
        ON DELETE RESTRICT
);