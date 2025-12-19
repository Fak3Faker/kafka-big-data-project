# Real-Time Data Streaming with Apache Kafka using Docker
📌 Kafka Big Data Project – Travail collaboratif
1. Objectif du projet

L’objectif de ce projet est de mettre en place une architecture Big Data simple basée sur Apache Kafka, en utilisant Docker pour la containerisation et GitHub pour le travail collaboratif.

Le projet démontre :

la mise en place d’un broker Kafka

la création d’un topic

l’échange de messages entre un producer et un consumer

la capacité à reproduire l’environnement sur une autre machine

2. Outils et applications à installer
🔧 Outils obligatoires

La deuxième personne doit installer exactement les outils suivants :

2.1 Git

Permet de récupérer le projet depuis GitHub et de travailler en collaboration.

Télécharger : https://git-scm.com/

Vérification :

git --version

2.2 Docker Desktop

Permet de lancer Kafka et Zookeeper sans installation locale complexe.

Télécharger : https://www.docker.com/products/docker-desktop/

Activer :

Docker Desktop lancé

WSL2 activé (Windows)

Vérification :

docker --version
docker compose version

2.3 PowerShell ou Terminal

Utilisé pour exécuter les commandes Git et Docker.

3. Récupération du projet (2ᵉ personne)
3.1 Cloner le dépôt GitHub
git clone https://github.com/Fak3Faker/kafka-big-data-project.git
cd kafka-big-data-project


Vérifier le contenu :

dir


On doit voir :

docker-compose.yml

producer/

consumer/

screenshots/

README.md

4. Lancement de Kafka avec Docker
4.1 Démarrer les services Kafka et Zookeeper

Dans le dossier du projet :

docker compose up -d

4.2 Vérifier que les conteneurs sont actifs
docker ps


Résultat attendu :

kafka → Up

zookeeper → Up

📸 Capture d’écran à prendre
➡️ 01_kafka_zookeeper_running.png

5. Accès au conteneur Kafka
docker exec -it kafka bash


📸 Capture d’écran à prendre
➡️ 02_enter_kafka_container.png

6. Création d’un topic Kafka
kafka-topics --create \
--topic test-topic \
--bootstrap-server localhost:9092 \
--partitions 1 \
--replication-factor 1


📸 Capture d’écran à prendre
➡️ 03_topic_created.png

7. Lancement du consumer (2ᵉ personne)
kafka-console-consumer \
--topic test-topic \
--bootstrap-server localhost:9092


📸 Capture d’écran à prendre
➡️ 04_consumer_waiting.png

⚠️ Le consumer reste en attente de messages.

8. Lancement du producer

Dans un nouveau terminal :

docker exec -it kafka bash


Puis :

kafka-console-producer \
--topic test-topic \
--bootstrap-server localhost:9092


Envoyer un message :

Hello Kafka


📸 Captures à prendre

05_producer_running.png

06_message_received.png

9. Travail collaboratif (GitHub)
9.1 Ajout des captures par la 2ᵉ personne

Placer les captures dans :

screenshots/


Puis :

git add screenshots
git commit -m "Add consumer execution screenshots"
git push

10. Structure finale du projet
kafka-big-data-project/
│
├── docker-compose.yml
├── producer/
├── consumer/
├── screenshots/
│   ├── 01_kafka_zookeeper_running.png
│   ├── 02_enter_kafka_container.png
│   ├── 03_topic_created.png
│   ├── 04_consumer_waiting.png
│   ├── 05_producer_running.png
│   └── 06_message_received.png
└── README.md

11. Conclusion

Ce projet montre :

la maîtrise de Kafka

l’utilisation de Docker Compose

le travail collaboratif avec GitHub

la capacité à reproduire un environnement Big Data

Il respecte les bonnes pratiques attendues dans un projet académique Big Data.
