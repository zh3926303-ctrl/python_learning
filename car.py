
import sqlite3

conn = sqlite3.connect ("car_manage.db")
print("Connected")

ownerschema = """
CREATE TABLE IF NOT EXISTS owner(
owner_id PRIMARY KEY,
name TEXT NOT NULL,
phone TEXT NOT NULL
)
"""
conn.execute(ownerschema)

Carsschema = """
CREATE TABLE IF NOT EXISTS cars(
car_id INTEGER PRIMARY KEY,
owner_id INTEGER NOT NULL,
brand TEXT NOT NULL,
model TEXT NOT NULL,
plate_number TEXT NOT NULL,
FOREIGN KEY (owner_id) REFERENCES owner(owner_id)
)
"""
conn.execute(Carsschema)

carsserviceschema = """
CREATE TABLE IF NOT EXISTS carsservices(
service_id INTEGER PRIMARY KEY,
car_id INTEGER NOT NULL,
service_type TEXT NOT NULL,
cost REAL NOT NULL,
FOREIGN KEY (car_id) REFERENCES cars(car_id)
)
"""
conn.execute(carsserviceschema)

conn.execute(
    """INSERT INTO owner(owner_id,name,phone)VALUES(?,?,?)ON CONFLICT(owner_id)
    DO UPDATE SET
    name = excluded.name,
    phone = excluded.phone""",
    (1,"Alex","0812345678")
)
conn.commit()
# print ("insert one owner")

# conn.execute(
#     "ALTER TABLE owner DROP COLUMN owner_id"
# )
# conn.commit()

# conn.execute(
#     "ALTER TABLE owner RENAME COLUMN owner TO owner_id"
# )
# conn.commit()
conn.executemany(
    """INSERT INTO owner(owner_id,name,phone) VALUES(?,?,?) ON CONFLICT(owner_id)
    DO UPDATE SET
    name = excluded.name,
    phone = excluded.phone""",
    [
        (2,"Mia","0898765432"),
        (3,"Noah","0823456789")
    ]
)
conn.commit()
# print("insert multiple owners")

conn.execute(
    """INSERT INTO cars(car_id,owner_id,brand,model,plate_number) VALUES(?,?,?,?,?)
    ON CONFLICT(car_id)
    DO UPDATE SET
    brand = excluded.brand,
    model = excluded.model""",
    (1,1,"toyyota","corolas","ab100")
)
conn.commit()
# print("insert one car")

conn.executemany(
    """INSERT INTO cars(car_id,owner_id,brand,model,plate_number) VALUES(?,?,?,?,?)ON CONFLICT (car_id)
    DO UPDATE SET
    brand = excluded.brand,
    model = excluded.model""",
    [
        (2,2,"Honda","Civic","CD-202"),
        (3,3,"Mazda","Mazda3","EF-303")
    ]
)
conn.commit()
# print("insert multiple cars")

conn.execute(
    """INSERT INTO carsservices(service_id,car_id,service_type,cost) VALUES(?,?,?,?) ON CONFLICT(service_id)
    DO UPDATE SET
    car_id = excluded.car_id,
    service_id = excluded.service_id""",
    (1,1,"Oil change","45.00")
)
conn.commit()
# # print("insert one carsservice")

conn.executemany(
    """INSERT INTO carsservices(service_id,car_id,service_type,cost)VALUES(?,?,?,?) ON CONFLICT(service_id)
    DO UPDATE SET
    car_id = excluded.car_id,
    service_id = excluded.service_id""",
    [
         (2,2,"Tire rotation","30.00"),
         (3,3,"Brake check","50.00")
    ]
)
conn.commit()
# print("insert multiple carsservices")

# conn.execute(
#     "UPDATE owner SET phone = ? WHERE owner_id = ?",
#     ("0801112222",1)
# )
# conn.commit()

# conn.execute(
#     "UPDATE cars SET model = ? WHERE car_id = ?",
#     ("Civic Sport",2)
# )
# conn.commit()

# conn.execute(
#     "UPDATE carsservices SET cost = ? WHERE service_id = ?",
#     ("55.00",1)
# )
# conn.commit()

# conn.execute(
#     "DELETE FROM owner WHERE owner_id = ?",
#     (3,)
# )
# conn.commit()

# conn.execute(
#     "DELETE FROM cars  WHERE car_id = ?",
#     (3,)
# )
# conn.commit()

# conn.execute(
#     "DELETE FROM carsservices WHERE service_id = ?",
#     (3,)
# )
# conn.commit()