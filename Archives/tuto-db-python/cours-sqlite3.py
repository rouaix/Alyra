# pip install duckdb
# duckdb -ui pour lancer l'interface via terminal
# et winget install DuckDB.DuckDB puis relanceer vscode
# winget install DuckDB.cli
# extension spatiale  install spatial / load spatial
# .venv/Scripts/activate
import sqlite3

#Init connexion to database
con = sqlite3.connect('tutoriel.db')

#Injection du script SQL
sql = con.executescript(""" 
CREATE TABLE IF NOT EXISTS user (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_nom TEXT(20) NOT NULL,
    user_prenom TEXT(50) NOT NULL,
    user_genre TEXT(50) NOT NULL,
    user_email TEXT(150) NOT NULL,
    user_role TEXT(50) NOT NULL,
    user_dc DATE
);

INSERT INTO user (user_nom, user_prenom, user_genre, user_email, user_role, user_dc)
VALUES
('Leroy', 'Emmanuel', 'masculin', 'emmanuel.leroy@gmail.fr', 'client', '2022-01-14'),
('Attal', 'Gabriel', 'masculin', 'attal.gabriel@gmail.fr', 'client', '2023-01-14'),
('Chirac', 'Jacques', 'masculin', 'jacques.chirac@gmail.fr', 'client', '2002-01-14'),
('Lang', 'Jacques', 'masculin', 'jacques.lang@mail.fr', 'client', '1989-01-14'),
('Dati', 'Rachida', 'feminin', 'rachida.dati@gmail.fr', 'client', '2012-01-14'),
('Royale', 'Ségolène', 'feminin', 'segolene.royale@gmail.fr', 'client', '2010-01-14'),
('Taubira', 'Christiane', 'feminin', 'christiane.taubira@gmail.fr', 'client', '2018-01-14'),
('Bachelot', 'Roselyne', 'feminin', 'roselyne.bachelot@gmail.fr', 'client', '2020-01-14');


PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_ref TEXT(250) NOT NULL,
    order_price REAL(50) NOT NULL,
    order_dc DATE,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user (user_id)
);

INSERT INTO orders (order_ref, order_price, order_dc, user_id)
VALUES
('Playstation 5', '789.99', '2022-01-14', '1'),
('Nintendo Switch', '499.99', '2022-01-14', '3'),
('Godzilla Roi des monstres', '49.00', '2023-01-12', '2'),
('Enceinte Bose', '499.00', '2019-01-12', '5'),
('Guitare Gibson', '2799.00', '2018-01-12', '4'),
('Modern Warfare', '79.00', '2018-01-12', '7'),
('La Patrouille - Le film', '79.00', '2018-01-12', '6'),
('L’aile ou la cuisse', '59.00', '2018-01-12', '8');

""")

# Ou avec un fichier externe
"""
with open("script.sql", "r", encoding="utf-8") as f:
    sql = f.read()
con.executescript(sql)
"""
#Close connexion
con.close()
