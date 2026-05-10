USE panoptinet_db;

INSERT INTO Location (Latitude, Longitude, SecurityLevel, PopularityIndex, ZoneName) VALUES
(28.6139, 77.2090, 'High', 9500, 'Neo-Delhi Civic Zone'),
(35.6895, 139.6917, 'Medium', 8700, 'Neo-Tokyo Citadel'),
(37.7749, -122.4194, 'Low', 4200, 'Silicon Citadel East'),
(19.0760, 72.8777, 'Low', 5300, 'Wastelands Delta');

INSERT INTO Person (FirstName, LastName, DOB) VALUES
('Arjun', 'Mehta', '2065-03-12'),     
('Liya', 'Fernandes', '2067-08-29'),  
('Vikram', 'Ramanathan', '2063-01-09'), 
('Taro', 'Fernandes', '2068-11-03'),     
('Nora', 'Chen', '2070-06-14'),      
('Kai', 'Yamamoto', '2071-12-22'),      
('Zara', 'Yamamoto', '2069-05-30');      

INSERT INTO User (PersonID, SSN, Status, Label, LoyaltyScore, LocID) VALUES
(1, 'SSN-1001', 'Active', 'Citizen', 75, 1),
(2, 'SSN-1002', 'Flagged', 'Rebel', 40, 4),
(3, 'SSN-1003', 'Active', 'Watcher', 65, 3),
(4, 'SSN-1004', 'Active', 'AI_Construct', 90, 2),
(5, 'SSN-1005', 'Erased', 'Influencer', 55, 1),
(6 , 'SSN-1006', 'Flagged', 'Citizen', 20, 3);

INSERT INTO User_Alias VALUES
(1, 'shadow_aris'),
(1, 'a_mehta_civic'),
(2, 'red_liya'),
(3, 'vr_watch01'),
(4, 'taro_unitx'),
(5, 'chen_bytes');

INSERT INTO Implant (ImplantID, UserID, Type, ActivationDate) VALUES
(101, 1, 'NeuroLink-v2', '2080-01-15'),
(102, 1, 'QuantumChip', '2081-02-20'),
(103, 1, 'NeuroLink-v1', '2079-11-10'),
(103, 2, 'NeuroLink-v2', '2080-01-15'),
(101, 2, 'QuantumChip', '2081-02-20'),
(102, 2, 'NeuroLink-v1', '2079-11-10'),
(104, 3, 'QuantumChip', '2082-06-18'),
(105, 3, 'NeuroLink-v2', '2080-09-30'),
(101, 4, 'NeuroLink-v1', '2078-12-05'),
(102, 4, 'QuantumChip', '2083-03-22'),
(103, 4, 'NeuroLink-v2', '2081-07-14'),
(104, 5, 'NeuroLink-v1', '2079-04-25'),
(105, 5, 'QuantumChip', '2082-11-11'),
(101, 6, 'QuantumChip', '2083-01-01'),
(102, 6, 'NeuroLink-v1', '2078-05-19');

INSERT INTO UserGroup (GroupName, ThreatRating, Type) VALUES
('RebelCell-X9', 85, 'RebelCell'),       
('CorpUnit-Aether', 20, 'CorpUnit'),     
('AICluster-Omni', 10, 'AICluster'),     
('Family-Mehta', 5, 'Family'),       
('Political-Sovereign', 15, 'Political');

INSERT INTO Belongs_To VALUES
(4, 1), -- Arjun → Family-Mehta
(2, 1), -- Arjun → CorpUnit-Aether
(1, 2), -- Liya → RebelCell-X9
(1, 3), -- Vikram → RebelCell-X9
(3, 4), -- Taro → AICluster-Omni
(2, 5), -- Nora → CorpUnit-Aether
(5, 2), -- Liya → Political-Sovereign
(5, 6); -- Kai → Political-Sovereign


INSERT INTO Friends_With VALUES
(1, 2),
(1, 3),
(2, 4),
(3, 5);

INSERT INTO Device (UserID, Type, OSVersion) VALUES
(1, 'AR_Glass', 'v4.3'),
(2, 'Neural_Drone', 'v5.1'),
(6, 'Console', 'v3.9'),
(4, 'AR_Glass', 'v6.0'),
(5, 'HomePod', 'v2.5');

INSERT INTO Post (Timestamp, ContentType, Content, UserID) VALUES
('2089-10-12 19:15:22', 'Text','good morning', 1),
('2089-10-13 22:47:05', 'Thought', 'resist control', 2),
('2089-10-11 08:31:10', 'Image', 'stop this', 3),
('2089-10-10 15:44:59', 'Video', 'freedom for everyone', 4),
('2089-10-15 09:02:12', 'Text', 'not this way', 5);

INSERT INTO Prediction (PredictionID, UserID, Date, EventType, Probability) VALUES
(501, 1, '2090-01-01', 'Migration', 0.25),
(501, 2, '2089-12-15', 'Rebellion', 0.82),
(502, 1, '2089-12-15', 'Rebellion', 0.82),
(503, 1, '2089-12-20', 'Betrayal', 0.12),
(504, 1, '2090-02-10', 'Migration', 0.05),
(504, 2, '2090-03-05', 'Betrayal', 0.33),
(505, 1, '2090-03-05', 'Betrayal', 0.33);

INSERT INTO Track_Device (GroupID, UserID, DeviceID, LocID, Timestamp) VALUES
(2, 1, 1, 1, '2089-10-12 19:15:22'),
(1, 2, 2, 4, '2089-10-13 22:47:05'),
(1, 3, 3, 4, '2089-10-11 08:31:10'),
(3, 4, 4, 2, '2089-10-10 15:44:59'),
(2, 5, 5, 1, '2089-10-15 09:02:12'),
(5, 6, 3, 3, '2089-10-14 11:23:45');

INSERT INTO Group_Presence VALUES
(1, 2, 1, 101, '2089-10-12', '19:15:22'),
(4, 1, 2, 102, '2089-10-13', '22:47:05'),
(4, 1, 1, 103, '2089-10-11', '08:31:10'),
(2, 3, 3, 104, '2089-10-10', '15:44:59'),
(1, 2, 3, 105, '2089-10-15', '09:02:12'),
(4, 5, 6, 101, '2089-10-14', '11:23:45');
