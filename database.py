import mysql.connector
import datetime

class Database:
    print("Đang tạo")
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="nhập pass của bản thân vào",
            database="tên đặt database là gì",
            use_pure = True  
        )
        self.cursor = self.conn.cursor()
        print("Kết nối database đã thành công")
    
    def chay_lenh(self, query, params = None):
        if params:
            self.cursor.execute(query,params)
        else:
            self.cursor.execute(query)
        self.conn.commit()
  
    def select(self, query, params = None):
        if params:
            self.cursor.execute(query, params)
        else:
            self.cursor.execute(query)
        return self.cursor.fetchall()


db = Database()
