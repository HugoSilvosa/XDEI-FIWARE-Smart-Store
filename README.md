# FIWARE Smart Store - Practical Assignment 3 (XDEI)

## Overview
This repository contains the code for the third practical assignment (Práctica 3) of the course "Data Management in Smart Environments" (Xestión de Datos en Entornos Intelixentes - XDEI), part of the Degree in Data Science and Engineering (GCED) at the Universidade da Coruña.

The application is an interactive web interface built using Flask that serves as middleware for a FIWARE Orion Context Broker using the NGSI-v2 specification. It enables the management and monitoring of a Smart Store. Additionally, the project includes scripts to configure subscriptions, send UltraLight 2.0 commands to actuators, and import a Grafana visualization dashboard connected to CrateDB via QuantumLeap.

---

## Authors
- **Hugo Silvosa**
- **Sergio Castiñeiras**

---

## Solution Architecture
The solution implements the reference FIWARE IoT architecture:

1. **Frontend / User Interface (Flask + Leaflet)**: Provides an intuitive view of the store inventory, visualizes physical store locations on an interactive map (OpenStreetMap), and handles registration of Orion subscriptions.
2. **Context Broker (Orion)**: The central component that stores and manages the real-time context data of all registered entities.
3. **IoT Agent (UltraLight 2.0)**: Acts as a bridge between the virtual or physical devices (doors, lamps, sensors) and Orion, translating measurements and executing commands.
4. **QuantumLeap**: Receives notification updates from the Context Broker when sensorized entities change and persists them as historical time-series data.
5. **CrateDB**: A distributed SQL database optimized for time-series data, acting as the historical data repository for QuantumLeap.
6. **Grafana**: A visualization tool that queries historical data from CrateDB to generate metrics and monitoring dashboards.

---

## Repository Structure
The project contains the following main files and directories:

*   **`app.py`**: The Flask web server hosting the user interface. It defines the following routes:
    *   `Home (/)` or `(/home)`: Welcome view presenting the architecture and entity diagram of the project.
    *   `Products (/products)` and `Product Details (/products/<id>)`: List and detailed product specifications, including checking inventory availability per product (`refProduct`).
    *   `Stores (/stores)` and `Store Details (/stores/<id>)`: List of physical stores and detailed store views. Features dynamic Leaflet.js maps centering on coordinates and listing the available inventory (`refStore`).
    *   `Subscriptions (/subscriptions)`: An interactive web manager to view, add, edit, and delete active subscriptions in the FIWARE Context Broker.
    *   `About (/about)`: Credits page naming the course and the developers.
*   **`ngsiv2.py`**: A wrapper module that encapsulates HTTP REST requests to the Orion Context Broker (NGSI-v2). It provides CRUD functions for entities, attributes, and subscriptions.
*   **`create_subscriptions.py`**: A script to initialize and register default subscriptions in Orion required for historical persistence in QuantumLeap:
    *   Global subscription for count updates on Motion Sensors (`Motion.*`).
    *   Global subscription for state updates on Doors (`Door.*`).
    *   Individual subscriptions for 4 Lamps (IDs `001` to `004`) tracking luminosity and location updates, configured with a rate-limiting throttling value of 5 seconds.
*   **`read_subscriptions.py`**: A CLI utility to display all active subscriptions in the Context Broker in a formatted table.
*   **`delete_all_subscriptions.py`**: A CLI utility to delete all registered subscriptions from the Context Broker in bulk.
*   **`start_comands.py` / `stop_comands.py`**: Scripts to simulate sending UltraLight 2.0 commands to IoT actuators:
    *   `start_comands.py`: Sends the `unlock` command to all doors and `on` to all lamps.
    *   `stop_comands.py`: Sends the `lock` command to all doors and `off` to all lamps.
*   **`FIWARE IoT Smart Store-1746551930201.json`**: An exported Grafana dashboard configuration file ready to be imported into the Grafana server.
*   **`requirements.txt`**: List of Python dependencies (Flask, requests, etc.).
*   **`templates/`**: Directory containing Jinja2 HTML templates for the web interface.
*   **`static/`**: Static directory containing stylesheets (`site.css`) and graphical resources (images and logos).

---

## Data Model (Context Entities)
Entities registered in the Context Broker are categorized into two main groups:

### Business Entities (Smart Store)
*   **Product** (`urn:ngsi-ld:Product:<id>`): Basic product information (name, price, etc.).
*   **Store** (`urn:ngsi-ld:Store:<id>`): Basic store information (address, geographic coordinates, etc.).
*   **InventoryItem** (`urn:ngsi-ld:InventoryItem:<id>`): Relationship mapping products to stores, showing stock quantities (`refStore` and `refProduct`).

### IoT Devices (Sensors and Actuators)
*   **Motion Sensors** (`Motion.*`): Sensors reporting motion counts.
*   **Doors** (`Door.*`): Actuators/sensors reporting door lock states (`lock` / `unlock`).
*   **Lamps** (IDs `001` to `004`): Actuators reporting luminosity and location coordinates, which accept remote `on` / `off` control commands.

---

## Configuration and Usage Instructions

### 1. Prerequisites
Ensure you have the FIWARE environment services running locally (typically managed using Docker Compose):
*   **Orion Context Broker** (port `1026`)
*   **IoT Agent UltraLight** (port `3001`)
*   **QuantumLeap** (port `8668`)
*   **CrateDB** and **Grafana** (port `3000`)

### 2. Installation
1. Clone the repository and navigate to its root folder.
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Initialize Subscriptions in the Context Broker
Configure historical time-series storage in QuantumLeap by executing:
```bash
python create_subscriptions.py
```
You can view the active subscriptions at any time by running:
```bash
python read_subscriptions.py
```

### 4. Start the Flask Application
Run the local development server for Flask:
```bash
python app.py
```
Open your browser and navigate to http://127.0.0.1:5000 to access the application.

### 5. Send Commands to Actuators
To interact with the smart store's actuators (doors and lamps), you can run the provided control scripts:
*   **Turn on devices and unlock doors**:
    ```bash
    python start_comands.py
    ```
*   **Turn off devices and lock doors**:
    ```bash
    python stop_comands.py
    ```

### 6. Import the Grafana Dashboard
1. Access Grafana (http://localhost:3000).
2. Go to **Dashboards** > **New** > **Import**.
3. Import the `FIWARE IoT Smart Store-1746551930201.json` file.
4. Select the PostgreSQL data source connected to CrateDB.
