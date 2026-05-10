# Panoptinet — Phase 4 Database Application

### IIIT Hyderabad — DnA25

### Team Submission

---

## 1. Overview

This project implements the **Panoptinet**, an oppressive surveillance database from the year 2089.
The schema (from Phase 3) has been fully implemented in **MySQL**, populated with coherent world-data, and connected to a **Python CLI application** that enables analysts, watchers, and archivists to query and modify the system.

The system supports **10 read (query) operations** and **8 write (modification) operations**, all executed using **raw SQL** from Python.

This README lists all available commands exactly in the order shown in the Python application and in the demonstration video.

---

## 2. How to Run the Application

### 2.1 Requirements

* Python 3.8+
* MySQL Server running locally
* `pymysql` library (`pip install pymysql`)

### 2.2 Steps

1. Start MySQL server.
2. Run the schema and population scripts:

```bash
mysql -u <username> -p 
SOURCE <absolute path for schema.sql>
SOURCE <absolute path for populate.sql>

```

3. Run the application:

```bash
python src/main_app.py
```

4. Enter MySQL username and password when prompted.

---

## 3. Application Functionalities

Below is a complete list of all commands the CLI can execute.

### 3.1 Read Operations (Queries)

#### 1. Detect Unreliable Citizens (Loyalty < 30)

Retrieves all users whose LoyaltyScore is below 30, along with their full name and current zone.
Used by MetaMind analysts to identify unstable citizens.

#### 2. Rebel Movement Trace Log

Shows cross-zone movement of users associated with RebelCell groups, using the Track_Device table.

#### 3. Neural Surveillance Report (Implant + Device + Zone)

Displays a joined report of each user’s implants, devices, and current location zone.
Used by Watchers to correlate neural activity with physical presence.

#### 4. Suspicion Report (Zone × Group)

Computes average LoyaltyScore and derived SuspicionLevel for each group within every zone.
Used by analysts to estimate unrest in territories.

#### 5. Banned Content Scanner

Lists posts containing banned keywords (“freedom”, “resist”).
Detects ideological violations.

#### 6. High Threat RebelCells

Retrieves all RebelCell groups with ThreatRating > 70.

#### 7. Average LoyaltyScore by Zone

Computes the mean loyalty for each surveillance zone.

#### 8. Family Members of Flagged Users

Finds all users who share last names with any flagged individual.
Used for extended family surveillance.

#### 9. Friends of Rebel Users

Lists friendships where at least one user is a RebelCell member.
Utilized for network-based threat propagation modeling.

#### 10. Users in High Security Zones

Shows all users currently located in zones with SecurityLevel = 'High'.

---

### 3.2 Write Operations (Modifications)

#### 11. Insert New User

Allows insertion of a new user with:

* PersonID reference
* SSN uniqueness enforcement
* Default values (Status='Active', Label='Citizen', LoyaltyScore=50)

#### 12. Insert Implant for User

Adds a new implant linked to an existing user, including activation date and implant type.

#### 13. Insert RebelCell Group + Auto-Link Flagged Users

Creates a new RebelCell group and automatically adds all users with Status='Flagged' to the group.

#### 14. Increase LoyaltyScore by 10

Applies a loyalty increment (with cap at 100) for a specific UserID.

#### 15. Update Zones to High Security

Automatically sets SecurityLevel='High' for zones whose computed SuspicionLevel exceeds 70.

#### 16. Decrease LoyaltyScore for Family of Flagged Users

Decreases LoyaltyScore for users who share last names with any flagged user.

#### 17. Insert Trace Activity

Adds a new tracking event into Track_Device with group, user, device, location, and timestamp.

#### 18. Delete Users with Status='Erased'

Deletes all users marked as Erased.
This operation triggers cascaded deletions of Implants, Devices, Posts, and Predictions.
