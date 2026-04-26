import pymysql

class MySQL:
    def __init__(self):
        self.ConnectDB()
        self.CreateDB()
        self.CreateTB()

    def ConnectDB(self):
        self.db = pymysql.connect(
            host="localhost",
            user="root",
            password="1234"
        )
        self.c = self.db.cursor()

    def CreateDB(self):
        self.c.execute("CREATE DATABASE IF NOT EXISTS restoran")
        self.c.execute("USE restoran")

    def CreateTB(self):
        self.c.execute('''
        CREATE TABLE IF NOT EXISTS menyuTB(
            id INT,
            name VARCHAR(50),
            address VARCHAR(50),
            maxFoodPrice INT,
            minFoodPrice INT,
            employeesCount INT,
            experience INT
        )
        ''')

    def InsertTB(self, id, name, add, max, min, emp, ex):
        self.c.execute(f'''
        INSERT INTO menyuTB VALUES(
            {id}, "{name}", "{add}", {max}, {min}, {emp}, {ex}
        )
        ''')
        self.db.commit()

    
    def vazifa_1(self):
        self.c.execute("SELECT * FROM menyuTB WHERE name LIKE 'm%r' ORDER BY maxFoodPrice")
        return self.c.fetchall()


    def vazifa_2(self):
        self.c.execute("SELECT name FROM menyuTB ORDER BY minFoodPrice ASC LIMIT 3")
        return self.c.fetchall()


    def vazifa_3(self):
        self.c.execute("SELECT name, maxFoodPrice FROM menyuTB ORDER BY experience DESC LIMIT 4")
        return self.c.fetchall()



m1 = MySQL()

# m1.InsertTB(1, "Mazza", "Toshkent", 120000, 30000, 25, 5)
# m1.InsertTB(2, "Rayhon", "Samarqand", 90000, 20000, 18, 7)
# m1.InsertTB(3, "OshMarkaz", "Buxoro", 70000, 15000, 12, 10)
# m1.InsertTB(4, "MilliyTaomlar", "Andijon", 110000, 25000, 20, 6)
# m1.InsertTB(5, "Marmaris", "Toshkent", 150000, 40000, 30, 8)
# m1.InsertTB(6, "SomsaHouse", "Namangan", 50000, 10000, 10, 4)
# m1.InsertTB(7, "BurgerCity", "Fargona", 80000, 20000, 15, 3)
# m1.InsertTB(8, "MasterFood", "Xiva", 95000, 22000, 17, 9)
# m1.InsertTB(9, "MChoyxona", "Qarshi", 60000, 15000, 11, 2)
# m1.InsertTB(10, "Miraziz", "Nukus", 130000, 35000, 22, 11)

# 1)
natija = m1.vazifa_1()
for i in natija:
    print(i)

# -----------------------------

# 2)
natija = m1.vazifa_2()
for i in natija:
    print(i)

# -----------------------------

# 3)
natija = m1.vazifa_3()
for i in natija:
    print(i)