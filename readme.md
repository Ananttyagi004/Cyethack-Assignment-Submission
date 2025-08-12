

# 🖥️ Process Monitoring System

A **Django + Python Agent** based system to monitor and visualize processes running on multiple hosts.
It consists of:

* **Monitoring Agent** (`agent.exe`) → runs on each host, collects process data, sends to server API.
* **Django Backend** → stores and serves process snapshots via REST API.
* **Frontend HTML View** → displays process hierarchy and system info.
* **Admin Panel** → manage hosts, snapshots, and process entries.

---

## 📂 Project Structure

```
backend/
│── agent/                # Monitoring agent source code
│   ├── agent.py          # Main process collection & upload script
│
│── core/                 # Django app with models, views, serializers
│   ├── models.py         # Host, ProcessSnapshot, ProcessEntry models
│   ├── views.py          # API endpoints
│   ├── admin.py          # Admin panel customization
│   ├── urls.py           # API routes
│
│── templates/            # HTML templates for process view
│
README.md
```

---

## ⚙️ Setup (Django Backend)

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```



### 3️⃣ Run Migrations

```bash
python manage.py migrate
```

### 4️⃣ Create Admin User

```bash
python manage.py createsuperuser
```

### 5️⃣ Start Server

```bash
python manage.py runserver
```

---
## 📦 Packaging Agent for Distribution

If you need to regenerate the agent `.exe`:

```bash
pyinstaller --onefile agent.py
```

## 🚀 Running the Agent

Simply run:

```bash
agent.exe
```

* The **API key** and **server URL** are already configured inside the agent.
* It will automatically collect the current process list and upload it to the backend.

---

## 📡 API Endpoints

| Method | Endpoint                             | Description                        |
| ------ | ------------------------------------ | ---------------------------------- |
| `POST` | `/processes/upload/`                 | Upload process snapshot            |
| `GET`  | `/hosts/`                            | List all hosts                     |
| `GET`  | `/hosts/<hostname>/snapshot/latest/` | Latest process snapshot for a host |

---

## 🖥️ Admin Panel

Login to `/admin/` to view and manage:

* **Hosts** → connected machines
* **Process Snapshots** → timestamped process lists
* **Process Entries** → details for each process

---

## 🌐 Frontend View

Visit:

```
/hosts/<hostname>/snapshot/latest/html/
```

to see:

* **Hostname**
* **Latest Snapshot Timestamp**
* **Process Hierarchy** with expandable sub-processes

---

## 🛡 Authentication

The agent uses an **API Key** for authentication:

* Stored within the `.exe`
* Sent in the `X-API-Key` header
* Validated by Django custom authentication (`AgentAPIKeyAuthentication`)

---

## 📦 Packaging Agent for Distribution

If you need to regenerate the agent `.exe`:

```bash
pyinstaller --onefile agent.py
```

This will create a standalone `agent.exe` in the `dist/` folder.


