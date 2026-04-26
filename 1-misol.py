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
        self.c.execute("CREATE DATABASE IF NOT EXISTS cp")
        self.c.execute("USE cp")

    def CreateTB(self):
        self.c.execute('''
        CREATE TABLE IF NOT EXISTS companyTB(
            name VARCHAR(50),
            location VARCHAR(50),
            capital INT,
            employees_count INT,
            establishedAt DATE,
            monthly_expenses INT
        )
        ''')

    def InsertTB(self, name, loc, cap, emp, est, ex):
        self.c.execute(f'''
        INSERT INTO companyTB VALUES(
            "{name}", "{loc}", {cap}, {emp}, "{est}", {ex}
        )
        ''')
        self.db.commit()


    def vazifa_1(self):
        self.c.execute("SELECT * FROM companyTB ORDER BY name ASC")
        return self.c.fetchall()
    

    def vazifa_2(self):
        self.c.execute("SELECT * FROM companyTB ORDER BY capital DESC")
        return self.c.fetchall()


    def vazifa_3(self):
        self.c.execute("SELECT * FROM companyTB ORDER BY employees_count LIMIT 1")
        return self.c.fetchall()


    def vazifa_4(self):
        self.c.execute("SELECT * FROM companyTB WHERE location = 'Toshkent'")
        return self.c.fetchall()
    

    def vazifa_5(self):
        self.c.execute("SELECT location, COUNT(*) FROM companyTB GROUP BY location")
        return self.c.fetchall()


m1 = MySQL()

# 1) 
natija = m1.vazifa_1()

# ------------------------

# 2)
natija = m1.vazifa_2()
for i in natija:
    print(i)

# --------------------------

# 3)
natija = m1.vazifa_3()
print(natija)

# --------------------------

# 4)
natija = m1.vazifa_4()
print(natija)

# --------------------------

# 5)
natija = m1.vazifa_5()
for i in natija:
    print(i)

# --------------------------




