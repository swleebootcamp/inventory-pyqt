from data_server_client import DataServerClient
import globals 
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QFileDialog
from PyQt5 import uic
import os


form_class = uic.loadUiType(os.path.join(os.path.dirname(os.path.abspath(__file__)), "upload_main_window.ui"))[0]

class UploadMainWindow(QMainWindow, form_class):
    def __init__(self, client: DataServerClient, parent = None):
        super().__init__(parent)
        self.setupUi(self)

        self.client_ = client

        cur = globals.g_conn.cursor()
        cur.execute("SELECT project_name FROM project")
        projects_list = cur.fetchall()

        for x in projects_list:
            self.project_comboBox.addItem(x[0])

    def select_files_toolButton_clicked(self):
        files = QFileDialog.getOpenFileNames(self, "Files to upload", "/home", "(*.*)")[0];

        files_len = len(files)
        self.tableWidget.setRowCount(files_len)

        for i in range(files_len):
            self.tableWidget.setItem(i, 2, QTableWidgetItem(files[i]))

        self.tableWidget.resizeColumnsToContents()
        self.tableWidget.setColumnWidth(0, 120)
        self.tableWidget.setColumnWidth(1, 120)

    def upload_pushButton_clicked(self):
        rows = self.tableWidget.rowCount()
        project = self.project_comboBox.currentText()

        ##
        # file_name null check 
        ##
        for r in range(rows):
            item = self.tableWidget.item(r, 0)
            if (item.text() == ""):
                print("file_name should not be empty")
                return 

        ##
        # Update database
        ##
        cur = globals.g_conn.cursor()
        for r in range(rows):
            file_name = self.tableWidget.item(r, 0).text()
            description = self.tableWidget.item(r, 1).text()
            path = self.tableWidget.item(r, 2).text() + "_upload"

            query = "INSERT INTO " + project + " VALUES ('" + file_name + "',  '" + description + "', '" + path + "')"
            cur.execute(query)
        
        globals.g_conn.commit()

        ##
        # Upload file
        ##
        table_name = self.project_comboBox.currentText()

        for r in range(rows):
            file_name = self.tableWidget.item(r, 0).text()
            file_path = self.tableWidget.item(r, 2).text()

            with open(file_path, "rb") as f:
                payload = bytearray(f.read())
                print(payload)
                self.client_.upload_request(table_name, file_name, payload)
