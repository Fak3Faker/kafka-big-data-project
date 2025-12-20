# Real-Time Data Streaming with Apache Kafka using Docker

## Project Description
This project demonstrates a real-time data streaming pipeline using **Apache Kafka** deployed with **Docker**.  
A Kafka producer sends user activity events in real time, while a Kafka consumer reads and displays these events instantly.  
The objective of this project is to understand how Apache Kafka works as a core component of a Big Data ecosystem.

---

## Chosen Tool: Apache Kafka
Apache Kafka is a distributed event streaming platform designed for high-throughput, fault-tolerant, and scalable real-time data streams.  
It is widely used for building real-time data pipelines and streaming applications.

---

## Why We Selected This Tool
We selected Apache Kafka because:
- It is a core Big Data technology used in real-world companies (Netflix, Uber, LinkedIn).
- It enables real-time data streaming instead of batch processing.
- It is scalable, distributed, and fault-tolerant.
- It integrates easily with other Big Data tools such as Spark, Hadoop, and data lakes.
- It perfectly fits the requirements of Option A (Technical Project).

---

## Installation Steps
The project was installed and executed locally using Docker on Windows.

### Prerequisites
- Windows 11
- Docker Desktop
- Python 3
- Git

### Step 1: Clone the Repository
### Step 2: Start Kafka and Zookeeper
### Step 3: Verify Running Containers
### Step 4: Create a Kafka Topic


## Minimal Working Example: Kafka Producer–Consumer
###Kafka Producer

The producer sends JSON-formatted user events to the Kafka topic user-events.

Example event:

{
  "user_id": 1,
  "action": "login",
  "timestamp": "2025-01-01T10:00:00"
}


The producer sends events every second using Python and the kafka-python library.


### Kafka Consumer

The consumer subscribes to the same Kafka topic and continuously listens for incoming messages.
Each received event is printed in real time in the terminal.

This confirms the following pipeline:

Producer → Kafka Broker → Consumer

## How Kafka Fits into a Big Data Ecosystem

Apache Kafka acts as the data ingestion and streaming layer in a Big Data architecture.

Typical Big Data integration:

Kafka ingests real-time data (user events, logs, IoT data).

Stream processing tools (Spark Streaming, Flink) process the data.

Data is stored in HDFS or a data lake.

Analytics tools (Hive, SQL engines) query processed data.

Dashboards or applications consume the final results.

Kafka decouples data producers from consumers and enables scalable real-time processing.

## Challenges Encountered and Solutions

### Docker Engine Not Running
Issue: Kafka containers failed to start because Docker Desktop was not running.
Solution: Started Docker Desktop and waited until the Docker engine was fully operational before launching containers.
### Kafka Connection Issues
Issue: Producer was unable to connect to Kafka initially.
Solution: Verified the bootstrap server configuration (localhost:9092) and ensured correct port exposure.
### Git Permission Errors
Issue: Permission denied error when cloning the repository into a system directory.
Solution: Cloned the repository inside the user Documents folder.


## My Setup Notes

This project helped us understand the importance of container orchestration and networking in Big Data systems.
One key challenge was diagnosing why Kafka commands failed even though Docker was installed. By analyzing Docker and Kafka logs, we learned that Kafka depends on a properly running Docker Linux engine and Zookeeper service.

This troubleshooting experience improved our understanding of:

Kafka and Zookeeper dependency management

Docker container lifecycle

Real-world debugging practices in Big Data environments

Screenshots and execution logs included in the screenshots/ folder document the full setup and execution process.
