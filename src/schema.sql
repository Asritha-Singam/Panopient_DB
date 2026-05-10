DROP DATABASE IF EXISTS panoptinet_db;
CREATE DATABASE panoptinet_db;
USE panoptinet_db;

CREATE TABLE Person (
    PersonID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(100) NOT NULL,
    LastName VARCHAR(100) NOT NULL,
    DOB DATE
);

CREATE TABLE Location (
    LocID INT AUTO_INCREMENT PRIMARY KEY,
    Latitude DECIMAL(10,7),
    Longitude DECIMAL(10,7),
    SecurityLevel ENUM('Low','Medium','High') DEFAULT 'Low',
    PopularityIndex INT,
    ZoneName VARCHAR(100) NOT NULL
);

CREATE TABLE User (
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    PersonID INT NOT NULL UNIQUE,
    SSN VARCHAR(20) UNIQUE NOT NULL,
    Status ENUM('Active','Flagged','Erased') DEFAULT 'Active',
    Label ENUM('Citizen','Influencer','Watcher','Rebel','AI_Construct') DEFAULT 'Citizen',
    LoyaltyScore INT CHECK (LoyaltyScore BETWEEN 0 AND 100) DEFAULT 50,
    LocID INT,

    FOREIGN KEY (PersonID)
        REFERENCES Person(PersonID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (LocID)
        REFERENCES Location(LocID)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

CREATE TABLE User_Alias (
    UserID INT,
    Alias VARCHAR(150),

    PRIMARY KEY(UserID, Alias),

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Implant (
    ImplantID INT,
    UserID INT NOT NULL,
    Type ENUM('NeuroLink-v1','NeuroLink-v2','QuantumChip'),
    ActivationDate DATE,

    PRIMARY KEY (ImplantID,USERID),

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Device (
    DeviceID INT AUTO_INCREMENT PRIMARY KEY,
    UserID INT UNIQUE NOT NULL,
    Type ENUM('AR_Glass','Neural_Drone','Console','HomePod'),
    OSVersion VARCHAR(100),

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE UserGroup (
    GroupID INT AUTO_INCREMENT PRIMARY KEY,
    GroupName VARCHAR(100) UNIQUE NOT NULL,
    ThreatRating INT CHECK (ThreatRating BETWEEN 0 AND 100),
    Type ENUM('Family','RebelCell','CorpUnit','AICluster','Political')
);

CREATE TABLE Belongs_To (
    GroupID INT,
    UserID INT,

    PRIMARY KEY (GroupID, UserID),

    FOREIGN KEY (GroupID)
        REFERENCES UserGroup(GroupID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Friends_With (
    UserID1 INT,
    UserID2 INT,

    PRIMARY KEY(UserID1, UserID2),

    FOREIGN KEY (UserID1)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (UserID2)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Post (
    PostID INT AUTO_INCREMENT PRIMARY KEY,
    Timestamp DATETIME,
    ContentType ENUM('Text','Image','Video','Thought') NOT NULL,
    Content VARCHAR(1000),
    UserID INT NOT NULL,

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Prediction (
    PredictionID INT,
    UserID INT NOT NULL,
    Date DATE,
    EventType ENUM('Betrayal','Rebellion','Migration'),
    Probability DECIMAL(5,2) CHECK (Probability >= 0 AND Probability <= 1),

    PRIMARY KEY (PredictionID, UserID),

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Track_Device (
    TraceID INT AUTO_INCREMENT PRIMARY KEY,
    GroupID INT,
    UserID INT NOT NULL,
    DeviceID INT NOT NULL,
    LocID INT NOT NULL,
    Timestamp DATETIME,

    FOREIGN KEY (GroupID)
        REFERENCES UserGroup(GroupID)
        ON DELETE SET NULL
        ON UPDATE CASCADE,

    FOREIGN KEY (UserID)
        REFERENCES USER(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (DeviceID)
        REFERENCES Device(DeviceID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (LocID)
        REFERENCES Location(LocID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE Group_Presence (
    LocID INT NOT NULL,
    GroupID INT NOT NULL,
    UserID INT NOT NULL,
    ImplantID INT NOT NULL,
    Date DATE,
    Time TIME,

    PRIMARY KEY(LocID, GroupID, UserID, ImplantID),

    FOREIGN KEY (LocID)
        REFERENCES Location(LocID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (GroupID)
        REFERENCES UserGroup(GroupID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (UserID)
        REFERENCES User(UserID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (UserID, ImplantID)
        REFERENCES Implant(UserID, ImplantID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
