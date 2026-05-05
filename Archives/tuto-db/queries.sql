CREATE TABLE films_data AS SELECT * FROM read_csv_auto('tmdb_5000_credits.csv');

SELECT 
    title, 
    trim(both '"' from json_extract(crew, '$[0].department')) AS departement,
    trim(both '"' from json_extract(crew, '$[0].job')) AS job,
    trim(both '"' from json_extract(crew, '$[0].name')) AS NAME
FROM films_data
WHERE json_extract(crew, '$[0].name') IS NOT NULL
LIMIT 100;

--DBeaver
SELECT title, json_extract("cast",'$[0].name') AS acteur_principal1,
json_extract("cast", '$[0].character') AS personnage
FROM tmdb_5000_credits
LIMIT 10;   
--DBeaver
SELECT title, json_extract(value,'$.name') AS realisateur
FROM tmdb_5000_credits, json_each(crew)
WHERE json_extract(value,'$.job') = 'Director';
--DBeaver
SELECT json_extract(value,'$.name') AS realisateur, COUNT(*) AS nb_films
FROM tmdb_5000_credits, json_each(crew)
WHERE json_valid("crew")
AND json_extract(value, '$.job') = 'Director'
GROUP BY realisateur
ORDER BY nb_films DESC
LIMIT 10;
