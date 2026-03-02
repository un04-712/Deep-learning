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
        except Exception as e:
            print("无法连接数据库",e)

    def operation_sql(self,sql):
        """
            执行sql语句
        """
        # 创建查询对象
        self.query = QSqlQuery()
        # 执行sql语句
        self.query.exec_(sql)

    def selectData(self,sql):
        self.operation_sql(sql)
        # 获取查询到的数据   record()返回一个QSqlRecord对象 包含查询结果的字段数量 字段名信息
        self.result = self.query.record()
        print(self.result)

        while self.query.next():  # 遍历每一行的数据
            for i in range(self.result.count()):
                print(self.query.value(i),end=" ")
            print()

    def search_table(self, username, fuzzy=None):
        if fuzzy:
            sql = f"SELECT * FROM product_info WHERE username LIKE '%{username}%'"
        else:
            sql = f"SELECT * FROM product_info WHERE username = '{username}'"
        if not self.operation_sql(sql):
            return []
        record = self.query.record()





if __name__ == '__main__':
    # 创建数据库连接
    my_sqlite = MysqlLite()

    my_sqlite.operation_sql("create table if not exists product_info(ID integer primary Key AUTOINCREMENT,username text,time int,sex text,std_number int,create_time timestamp,photo blob)")

