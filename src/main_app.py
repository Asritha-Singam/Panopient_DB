import pymysql
import sys
from getpass import getpass

def get_db_connection(db_user, db_pass, db_host, db_name):
    try:
        connection = pymysql.connect(
            host=db_host,
            user=db_user,
            password=db_pass,
            database=db_name,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )
        print("Database connection successful.")
        return connection
    except pymysql.Error as e:
        print(f"Error connecting to MySQL Database: {e}", file=sys.stderr)
        return None

# 1. Users with LoyaltyScore < 30
def read_unreliable_users(connection):
    print("\n--- Users with LoyaltyScore < 30 ---")
    sql = """
        SELECT U.UserID, P.FirstName, P.LastName, U.LoyaltyScore, L.ZoneName
        FROM User U
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN Location L ON U.LocID = L.LocID
        WHERE U.LoyaltyScore < 30;
    """
    run_read_query(connection, sql)


# 2. Rebel Movement Trace Log
def read_rebel_traces(connection):
    print("\n--- Rebel Movement Across Zones ---")
    sql = """
        SELECT 
            TD.Timestamp,
            CONCAT(P.FirstName, ' ', P.LastName) AS PersonName,
            G.GroupName,
            L.ZoneName
        FROM Track_Device TD
        JOIN User U ON TD.UserID = U.UserID
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN UserGroup G ON TD.GroupID = G.GroupID
        JOIN Location L ON TD.LocID = L.LocID
        WHERE G.Type = 'RebelCell'
        ORDER BY TD.Timestamp DESC;
    """
    run_read_query(connection, sql)


# 3. Neural Surveillance Report
def read_implant_device_zone(connection):
    print("\n--- Neural Surveillance Report ---")
    sql = """
        SELECT 
            CONCAT(P.FirstName, ' ', P.LastName) AS PersonName,
            U.UserID,
            I.Type AS ImplantType,
            D.Type AS DeviceType,
            L.ZoneName
        FROM User U
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN Implant I ON I.UserID = U.UserID
        JOIN Device D ON D.UserID = U.UserID
        JOIN Location L ON U.LocID = L.LocID;
    """
    run_read_query(connection, sql)


# 4. Suspicion Report (Zone × Group)
def read_suspicion_report(connection):
    print("\n--- Zone × Group Suspicion Report ---")
    sql = """
        SELECT 
            L.ZoneName,
            G.GroupName,
            AVG(U.LoyaltyScore) AS AvgLoyalty,
            AVG(
                100 - (U.LoyaltyScore * 0.8) +
                (SELECT COUNT(*)
                 FROM Belongs_To B2 
                 JOIN UserGroup G2 ON B2.GroupID = G2.GroupID
                 WHERE B2.UserID = U.UserID AND G2.Type='RebelCell') * 10
            ) AS AvgSuspicion
        FROM User U
        JOIN Location L ON U.LocID = L.LocID
        JOIN Belongs_To B ON U.UserID = B.UserID
        JOIN UserGroup G ON B.GroupID = G.GroupID
        GROUP BY L.ZoneName, G.GroupID;
    """
    run_read_query(connection, sql)


# 5. Banned Content Posts
def read_banned_posts(connection):
    print("\n--- Banned Keyword Search (freedom/resist) ---")
    sql = """
        SELECT PostID, UserID, Timestamp, Content
        FROM Post
        WHERE Content LIKE '%freedom%' OR Content LIKE '%resist%';
    """
    run_read_query(connection, sql)


# 6. High Threat RebelCells
def read_high_threat_rebels(connection):
    print("\n--- High Threat RebelCell Groups ---")
    sql = """
        SELECT GroupName, ThreatRating
        FROM UserGroup
        WHERE Type='RebelCell' AND ThreatRating > 70;
    """
    run_read_query(connection, sql)


# 7. Average LoyaltyScore per Zone
def read_avg_loyalty_by_zone(connection):
    print("\n--- Average LoyaltyScore by Zone ---")
    sql = """
        SELECT L.ZoneName, AVG(U.LoyaltyScore) AS AvgLoyalty
        FROM User U
        JOIN Location L ON U.LocID = L.LocID
        GROUP BY L.ZoneName;
    """
    run_read_query(connection, sql)


# 8. Family Members of Flagged Users
def read_flagged_family(connection):
    print("\n--- Family Members of Flagged Users ---")
    sql = """
        SELECT U.UserID, CONCAT(P.FirstName, ' ', P.LastName) AS PersonName,
               L.ZoneName, U.Status
        FROM User U
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN Location L ON U.LocID = L.LocID
        WHERE P.LastName IN (
            SELECT P2.LastName
            FROM User U2
            JOIN Person P2 ON U2.PersonID = P2.PersonID
            WHERE U2.Status='Flagged'
        );
    """
    run_read_query(connection, sql)


# 9. Friends-of-Rebels
def read_friends_of_rebels(connection):
    print("\n--- Friends of Rebel Users ---")
    sql = """
        SELECT 
            F.UserID1 AS RebelAssociate,
            F.UserID2 AS FriendOfRebel
        FROM Friends_With F
        JOIN Belongs_To B ON F.UserID1 = B.UserID
        JOIN UserGroup G ON B.GroupID = G.GroupID
        WHERE G.Type = 'RebelCell';
    """
    run_read_query(connection, sql)


# 10. Users in High Security Zones
def read_high_security_users(connection):
    print("\n--- Users in High SecurityLevel Zones ---")
    sql = """
        SELECT 
            U.UserID,
            CONCAT(P.FirstName, ' ', P.LastName) AS PersonName,
            L.ZoneName,
            L.SecurityLevel,
            U.LoyaltyScore
        FROM User U
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN Location L ON U.LocID = L.LocID
        WHERE L.SecurityLevel='High';
    """
    run_read_query(connection, sql)

# 1. INSERT New User
def write_insert_user(connection):
    print("\n--- Insert New User ---")
    person_id = input("Enter PersonID: ")
    ssn = input("Enter SSN: ")
    loc_id = input("Enter Location ID: ")

    sql = """INSERT INTO User (PersonID, SSN, Status, Label, LoyaltyScore, LocID)
             VALUES (%s, %s, 'Active', 'Citizen', 50, %s);"""

    commit_write(connection, sql, (person_id, ssn, loc_id))

# 2. INSERT Implant for User
def write_insert_implant(connection):
    print("\n--- Insert Implant for User ---")
    implant_id = input("ImplantID: ")
    user_id = input("UserID: ")
    type_ = input("Implant Type: ")
    date = input("Activation Date (YYYY-MM-DD): ")

    sql = """INSERT INTO Implant (ImplantID, UserID, Type, ActivationDate)
             VALUES (%s, %s, %s, %s);"""

    commit_write(connection, sql, (implant_id, user_id, type_, date))


# 3. INSERT RebelCell + Auto-add Flagged Users
def write_insert_rebel_group(connection):
    print("\n--- Insert New RebelCell Group ---")
    name = input("Group Name: ")
    threat = input("Initial ThreatRating: ")

    sql_group = """INSERT INTO UserGroup (GroupName, ThreatRating, Type)
                   VALUES (%s, %s, 'RebelCell');"""

    commit_write(connection, sql_group, (name, threat))

    sql_link = """INSERT INTO Belongs_To (GroupID, UserID)
                  SELECT LAST_INSERT_ID(), UserID FROM User WHERE Status='Flagged';"""

    commit_write(connection, sql_link)



# 4. UPDATE Loyalty +10
def write_update_loyalty_increase(connection):
    print("\n--- Increase LoyaltyScore by 10 ---")
    user_id = input("Enter UserID: ")

    sql = """UPDATE User
             SET LoyaltyScore = LEAST(LoyaltyScore + 10, 100)
             WHERE UserID = %s;"""

    commit_write(connection, sql, (user_id,))



# 5. UPDATE Zones to High Security
def write_update_zone_security(connection):
    print("\n--- Update Zones to High Security (Suspicion > 70) ---")

    sql = """
        UPDATE Location
        SET SecurityLevel='High'
        WHERE LocID IN (
            SELECT LocID FROM (
                SELECT L.LocID,
                AVG(
                    100 - (U.LoyaltyScore * 0.8) +
                    (SELECT COUNT(*)
                     FROM Belongs_To B2 
                     JOIN UserGroup G2 ON B2.GroupID = G2.GroupID
                     WHERE B2.UserID = U.UserID AND G2.Type='RebelCell') * 10
                ) AS AvgSuspicion
                FROM User U
                JOIN Location L ON U.LocID = L.LocID
                GROUP BY L.LocID
            ) X
            WHERE AvgSuspicion > 70
        );
    """

    commit_write(connection, sql)



# 6. UPDATE Loyalty -10 for Family of Flagged Users
def write_update_loyalty_family(connection):
    print("\n--- Decrease LoyaltyScore by 10 for Family of Flagged Users ---")

    sql = """
        UPDATE User U
        JOIN Person P ON U.PersonID = P.PersonID
        JOIN (
            SELECT P2.LastName AS LastName
            FROM User U2
            JOIN Person P2 ON U2.PersonID = P2.PersonID
            WHERE U2.Status='Flagged'
        ) flagged ON P.LastName = flagged.LastName
        SET U.LoyaltyScore = GREATEST(U.LoyaltyScore - 10, 0);
    """

    commit_write(connection, sql)



# 7. INSERT Trace Activity
def write_insert_trace(connection):
    print("\n--- Insert Trace Activity ---")
    group_id = input("GroupID: ")
    user_id = input("UserID: ")
    device_id = input("DeviceID: ")
    loc_id = input("LocationID: ")
    timestamp = input("Timestamp (YYYY-MM-DD HH:MM:SS): ")

    sql = """INSERT INTO Track_Device (GroupID, UserID, DeviceID, LocID, Timestamp)
             VALUES (%s, %s, %s, %s, %s);"""

    commit_write(connection, sql, (group_id, user_id, device_id, loc_id, timestamp))



# 8. DELETE Erased Users
def write_delete_erased(connection):
    print("\n--- Delete Users with Status = 'Erased' ---")
    sql = """DELETE FROM User WHERE Status='Erased';"""
    commit_write(connection, sql)

def run_read_query(connection, sql, params=None):
    try:
        with connection.cursor() as cursor:
            cursor.execute(sql, params)
            rows = cursor.fetchall()

            if not rows:
                print("No results found.")
                return

            columns = rows[0].keys()

            col_widths = {col: len(col) for col in columns}

            for row in rows:
                for col in columns:
                    col_widths[col] = max(col_widths[col], len(str(row[col])))

            separator = "+".join("-" * (col_widths[col] + 2) for col in columns)
            separator = "+" + separator + "+"

            print(separator)
            header = "| " + " | ".join(f"{col:<{col_widths[col]}}" for col in columns) + " |"
            print(header)
            print(separator)

            for row in rows:
                line = "| " + " | ".join(f"{str(row[col]):<{col_widths[col]}}" for col in columns) + " |"
                print(line)

            print(separator)

    except Exception as e:
        print(f"Error: {e}")


def commit_write(connection, sql, params=None):
    try:
        with connection.cursor() as cursor:
            cursor.execute(sql, params)
        connection.commit()
        print("Operation successful.")
    except Exception as e:
        connection.rollback()
        print(f"Error: {e}")

def main_cli(connection):
    while True:
        print("\n================ PANOPTINET INTERFACE ================")
        print("READ OPERATIONS")
        print(" 1. Detect Unreliable Citizens (Loyalty < 30)")
        print(" 2. Rebel Movement Trace Log")
        print(" 3. Neural Surveillance Report (Implant + Device + Zone)")
        print(" 4. Suspicion Report (Zone × Group)")
        print(" 5. Banned Content Scanner")
        print(" 6. High Threat RebelCells")
        print(" 7. Average LoyaltyScore by Zone")
        print(" 8. Family Members of Flagged Users")
        print(" 9. Friends of Rebel Users")
        print("10. Users in High Security Zones\n")

        print("WRITE OPERATIONS")
        print("11. Insert New User")
        print("12. Insert Implant for User")
        print("13. Insert RebelCell Group + Auto-Link Flagged Users")
        print("14. Increase LoyaltyScore by 10")
        print("15. Update Zones to High Security")
        print("16. Decrease LoyaltyScore for Family of Flagged Users")
        print("17. Insert Trace Activity")
        print("18. Delete Erased Users")
        print("q. Quit")
        print("=======================================================")

        choice = input("Enter choice: ").strip().lower()

        if choice == '1': read_unreliable_users(connection)
        elif choice == '2': read_rebel_traces(connection)
        elif choice == '3': read_implant_device_zone(connection)
        elif choice == '4': read_suspicion_report(connection)
        elif choice == '5': read_banned_posts(connection)
        elif choice == '6': read_high_threat_rebels(connection)
        elif choice == '7': read_avg_loyalty_by_zone(connection)
        elif choice == '8': read_flagged_family(connection)
        elif choice == '9': read_friends_of_rebels(connection)
        elif choice == '10': read_high_security_users(connection)

        elif choice == '11': write_insert_user(connection)
        elif choice == '12': write_insert_implant(connection)
        elif choice == '13': write_insert_rebel_group(connection)
        elif choice == '14': write_update_loyalty_increase(connection)
        elif choice == '15': write_update_zone_security(connection)
        elif choice == '16': write_update_loyalty_family(connection)
        elif choice == '17': write_insert_trace(connection)
        elif choice == '18': write_delete_erased(connection)

        elif choice == 'q':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    DB_HOST = 'localhost'
    DB_NAME = 'panoptinet_db'

    print("Enter MySQL credentials.")
    DB_USER = input("Username: ").strip()
    DB_PASS = getpass("Password: ")

    conn = get_db_connection(DB_USER, DB_PASS, DB_HOST, DB_NAME)

    if conn:
        main_cli(conn)
        conn.close()
        print("Database connection closed.")
    else:
        print("Failed to connect. Exiting.")
        sys.exit(1)
