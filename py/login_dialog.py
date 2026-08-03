import globals 
from PyQt5.QtWidgets import QDialog, QMessageBox
from PyQt5 import uic
import pymysql, os


form_class = uic.loadUiType(os.path.join(os.path.dirname(os.path.abspath(__file__)), "login.ui"))[0]

class LoginDialog(QDialog, form_class):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setupUi(self)

    def login_pushButton_clicked(self):

        login_info = dict(
            host = self.server_ip_lineEdit.text(),
            port = int(self.port_lineEdit.text()),
            user = self.id_lineEdit.text(),
            password = self.password_lineEdit.text()
        )

        try:
            globals.g_conn = pymysql.connect(**login_info)
            self.accept()
        except:
            QMessageBox.critical(self, "Error", "Login error")
        

