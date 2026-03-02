import os.path

from PyQt5.QtSql import QSqlQuery,QSqlDatabase

class MysqlLite:
    def __init__(self):
        """
            连接数据库
        """
        try:
                 # 创建数据库连接
                self.database = QSqlDatabase.addDatabase('QSQLITE')
                 # 设置数据库名称
                self.database.setDatabaseName("user.db")
                # 连接数据库
                self.database.open()
                self.check_and_create_table()
                self.query = QSqlQuery()
        except Exception as e:
            print("无法连接数据库",e)

    def operation_sql(self,sql):
        """
            执行sql语句
        """
        self.query = QSqlQuery()
        result = self.query.exec_(sql)
        # if result:
        #     print("SQL执行成功")
        #     return True
        # else:
        #     print(f"SQL执行失败,原因{self.query.lastError().text()}")
        #     return False

    def selectData(self,sql):
        self.operation_sql(sql)
        # 获取查询到的数据   record()返回一个QSqlRecord对象 包含查询结果的字段数量 字段名信息
        self.result = self.query.record()

        while self.query.next():  # 遍历每一行的数据
            for i in range(self.result.count()):
                print(self.query.value(i),end=" ")
            print()

    def check_and_create_table(self):
        """
        检查表是否存在，不存在则创建表
        """
        check_query = QSqlQuery(self.database)
        check_query.exec("SELECT name FROM sqlite_master WHERE type='table' AND name='student_info';")
        if not check_query.next():
            print("正在创建表...")
            create_sql = """
                        CREATE TABLE student_info(
                            ID INTEGER PRIMARY KEY AUTOINCREMENT,
                            姓名 TEXT NOT NULL,
                            年龄 INTEGER,
                            性别 TEXT,
                            学号 INTEGER UNIQUE, 
                            录入时间 TIMESTAMP,
                            照片 BLOB
                        )
            """
            if check_query.exec(create_sql):
                print(" 学生信息表创建成功！")
                return True
            else:
                print(f"表创建失败: {check_query.lastError().text()}")
                return False
        else:
            print("学生信息表已存在")
            return True

    def search_table(self,name):
        sql = f"select * from student_info where 姓名 like '%{name}%'"
        self.selectData(sql)

    def add_info(self,name,age,sex,number,time,photo_path=None):
        """
        :param name: 姓名
        :param age: 年龄
        :param sex: 性别
        :param number: 学号
        :param time: 录入时间
        :param photo_path: 照片
        :return:
        """
        check_sql = f"select COUNT(*) from student_info where 学号 = {number}"
        self.query = QSqlQuery()
        if not self.query.exec_(check_sql):
            print("学号检查查询执行失败")
            return False

        self.query.next()
        count = self.query.value(0)
        if count > 0:
            print(f"学号 {number} 已存在，请勿重复添加！")
            return False

        photo_data = None
        if photo_path and os.path.exists(photo_path):
            with open(photo_path, 'rb') as f:
                photo_data = f.read()
                print("已读取图片")

        if photo_data:
            sql = """
                insert into student_info(姓名,年龄,性别,学号,录入时间,照片)
                VALUES(?,?,?,?,?,?)
            """
            self.query = QSqlQuery()
            self.query.prepare(sql)
            self.query.addBindValue(name)
            self.query.addBindValue(age)
            self.query.addBindValue(sex)
            self.query.addBindValue(number)
            self.query.addBindValue(time)
            if len(photo_data) > 0:
                self.query.addBindValue(photo_data)
            else:
                self.query.addBindValue(None)  # 无图片时显式绑定NULL
        else:
            sql = """
                insert into student_info(姓名,年龄,性别,学号,录入时间)
                VALUES(?,?,?,?,?)
            """
            self.query = QSqlQuery()
            self.query.prepare(sql)
            self.query.addBindValue(name)
            self.query.addBindValue(age)
            self.query.addBindValue(sex)
            self.query.addBindValue(number)
            self.query.addBindValue(time)

        result = self.query.exec_()
        if result:
            print(f"学生 {name} 信息添加成功！")
            return True
        else:
            print(f"添加失败: {self.query.lastError().text()}")
            return False



if __name__ == '__main__':
    # 创建数据库连接
    my_sqlite = MysqlLite()
    my_sqlite.add_info("张三",18,"男",202601140003,"2023-05-05",r"D:\Desktop\face_ai\dataset\images\test\img.png")
    my_sqlite.search_table("张三")

