from data_server_client import DataServerClient
from upload_main_window import UploadMainWindow
import globals 
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QFileDialog
from PyQt5 import uic
import os


form_class = uic.loadUiType(os.path.join(os.path.dirname(os.path.abspath(__file__)), "main_window.ui"))[0]

class MainWindow(QMainWindow, form_class):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setupUi(self)

        # read projects
        cur = globals.g_conn.cursor()
        cur.execute("USE experiment_data_management")
        cur.execute("SELECT project_name FROM project")
        projects_list = cur.fetchall()

        for x in projects_list:
            self.project_comboBox.addItem(x[0])

        self.project_comboBox_currentTextChanged(projects_list[0][0])

        # instantiate data server client
        self.client_ = DataServerClient("127.0.0.1", 1234)

        self.upload_w = UploadMainWindow(self.client_, self)

    def run_query_and_update_table(self, query: str):
        cur = globals.g_conn.cursor()
        cur.execute(query)
        project_details = cur.fetchall()

        self.tableWidget.clear()
        self.tableWidget.setHorizontalHeaderLabels(["filename", "description", "path"])        
        self.tableWidget.setRowCount(len(project_details))

        for r, x in enumerate(project_details):
            self.tableWidget.setItem(r, 0, QTableWidgetItem(x[0]))
            self.tableWidget.setItem(r, 1, QTableWidgetItem(x[1]))
            self.tableWidget.setItem(r, 2, QTableWidgetItem(x[2]))
        self.tableWidget.resizeColumnsToContents()

    def project_comboBox_currentTextChanged(self, project_name):
        query = "SELECT * FROM " + project_name
        self.run_query_and_update_table(query)

    def query_pushButton_clicked(self):
        project_name = self.project_comboBox.currentText()
        query_type = self.query_comboBox.currentText()
        query_text = self.query_lineEdit.text()

        query = ""
        if query_text == "":
            query = "SELECT * FROM " + project_name
        else:
            if query_type == "Filename":
                query = "SELECT * FROM " + project_name + " WHERE file_name LIKE '%" + query_text + "%'"
            elif query_type == "Description":
                query = "SELECT * FROM " + project_name + " WHERE description LIKE '%" + query_text + "%'"

        self.run_query_and_update_table(query)

    def download_pushButton_clicked(self):
        table_name = self.project_comboBox.currentText()
        rows = self.tableWidget.rowCount()
        for i in range(rows):
            file_name = self.tableWidget.item(i, 0).text()
            payload = self.client_.download_request(table_name, file_name)
            print("\n<", file_name, ">")
            print(payload.decode())

        # folder_path = QFileDialog.getExistingDirectory(self, "Download directory", "/home", QFileDialog.ShowDirsOnly)
        # if len(folder_path) > 0:
        #     rows = self.tableWidget.rowCount()
        #     for i in range(rows):
        #         file_name = self.tableWidget.item(i, 0).text()
        #         self.client_.download_request(table_name, file_name);

    def update_pushButton_clicked(self):
        cur = globals.g_conn.cursor()

        table_name = self.project_comboBox.currentText()
        rows = self.tableWidget.rowCount()

        for r in range(rows):
            file_name = self.tableWidget.item(r, 0).text()
            description = self.tableWidget.item(r, 1).text()
            print("\n<", file_name, ">")
            self.client_.delete_request(table_name, file_name)

            query = "UPDATE " + table_name + " SET description = '" + description + "' " + " WHERE file_name = '" + file_name + "'"
            cur.execute(query)

        globals.g_conn.commit()

    def delete_pushButton_clicked(self):
        cur = globals.g_conn.cursor()

        table_name = self.project_comboBox.currentText()
        rows = self.tableWidget.rowCount()

        for r in range(rows):
            file_name = self.tableWidget.item(r, 0).text()
            print("\n<", file_name, ">")
            self.client_.delete_request(table_name, file_name)

            query = "DELETE FROM " + table_name + " WHERE file_name = '" + file_name + "'"
            cur.execute(query)

        globals.g_conn.commit()

    def upload_pushButton_clicked(self):
        self.upload_w.show();
        