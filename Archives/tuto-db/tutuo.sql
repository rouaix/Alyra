CREATE TABLE clients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    telephone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE produits (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    description TEXT,
    prix_ht DECIMAL(10, 2) NOT NULL CHECK (prix_ht >= 0),
    tva DECIMAL(3, 2) NOT NULL DEFAULT 0.20,
    stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE commandes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    client_id INT NOT NULL,
    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    statut ENUM('en_attente', 'expédiée', 'livrée', 'annulée') DEFAULT 'en_attente',

    adresse_livraison VARCHAR(255),
    ville VARCHAR(100),
    code_postal VARCHAR(20),
    pays VARCHAR(100),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_client_commande
        FOREIGN KEY (client_id)
        REFERENCES clients(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

INSERT INTO clients (id, nom, email, telephone) VALUES
(1, 'Alice Dupont', 'alice.dupont@email.com', '0601020304'),
(2, 'Bob Martin', 'bob.martin@email.com', '0611223344'),
(3, 'Claire Bernard', 'claire.bernard@email.com', '0622334455'),
(4, 'David Leroy', 'david.leroy@email.com', '0633445566'),
(5, 'Emma Fabre', 'emma.fabre@email.com', '0644556677');

INSERT INTO produits (id, nom, description, prix_ht, tva, stock) VALUES
(1, 'Ordinateur Portable', '15 pouces, 16 Go RAM', 799.99, 0.20, 10),
(2, 'Clavier Mecanique', 'AZERTY, rétroéclairé', 99.99, 0.20, 30),
(3, 'Souris Ergonomique', 'Sans fil', 49.99, 0.20, 0),
(4, 'Écran 27 pouces', '4K UHD', 299.99, 0.20, 5),
(5, 'Casque Audio', 'Réduction de bruit', 149.99, 0.20, 2);

INSERT INTO commandes
(id, client_id, date_creation, statut, adresse_livraison, ville, code_postal, pays)
VALUES
(1, 1, NOW() - INTERVAL 5 DAY, 'livrée', '10 rue des Lilas', 'Paris', '75000', 'France'),
(2, 2, NOW() - INTERVAL 15 DAY, 'expédiée', '25 avenue Jean Jaurès', 'Lyon', '69000', 'France'),
(3, 1, NOW() - INTERVAL 40 DAY, 'livrée', '10 rue des Lilas', 'Paris', '75000', 'France'),
(4, 4, NOW() - INTERVAL 2 DAY, 'en_attente', '8 chemin du Lavoir', 'Nice', '06000', 'France'),
(5, 2, NOW() - INTERVAL 3 DAY, 'annulée', '25 avenue Jean Jaurès', 'Lyon', '69000', 'France');

INSERT INTO commande_produit (commande_id, produit_id, quantite) VALUES
(1, 1, 1),
(1, 2, 2),
(2, 3, 2),
(2, 1, 3),
(3, 4, 2),
(3, 5, 1),
(4, 1, 4),
(4, 2, 1),
(4, 3, 1),
(5, 5, 2);

SELECT
    c.id,
    c.nom,
    c.email,
    COUNT(cmd.id) AS nb_commandes
FROM clients c
LEFT JOIN commandes cmd ON cmd.client_id = c.id
GROUP BY c.id, c.nom, c.email;

SELECT id, nom, stock
FROM produits
WHERE stock = 0
ORDER BY nom ASC;

SELECT
    cmd.id AS id_commande,
    c.nom AS client,
    cmd.statut,
    SUM(cp.quantite) AS total_produits
FROM commandes cmd
JOIN clients c ON c.id = cmd.client_id
LEFT JOIN commande_produit cp ON cp.commande_id = cmd.id
WHERE cmd.date_creation >= NOW() - INTERVAL 30 DAY
GROUP BY cmd.id, c.nom, cmd.statut;

SELECT
    cmd.id AS id_commande,
    c.nom AS nom_client,
    SUM(cp.quantite * p.prix_ht) AS total_ht
FROM commandes cmd
JOIN clients c ON c.id = cmd.client_id
JOIN commande_produit cp ON cp.commande_id = cmd.id
JOIN produits p ON p.id = cp.produit_id
GROUP BY cmd.id, c.nom;

SELECT
    p.id,
    p.nom,
    SUM(cp.quantite) AS quantite_totale
FROM commande_produit cp
JOIN produits p ON p.id = cp.produit_id
GROUP BY p.id, p.nom
HAVING quantite_totale > 100;

SELECT
    c.id,
    c.nom,
    c.email,
    SUM(cp.quantite * p.prix_ht) AS total_achats
FROM clients c
JOIN commandes cmd ON cmd.client_id = c.id
JOIN commande_produit cp ON cp.commande_id = cmd.id
JOIN produits p ON p.id = cp.produit_id
GROUP BY c.id, c.nom, c.email
ORDER BY total_achats DESC
LIMIT 5;

