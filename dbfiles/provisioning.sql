DROP TABLE IF EXISTS entries;
CREATE TABLE entries (
    id serial primary key,
    name text not null,
    message text not null,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
