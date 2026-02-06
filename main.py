from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QApplication, QMainWindow, QDialog, QMessageBox, QLabel, QPushButton, QLineEdit
import sys
import traceback
import pyperclip
from random import randint
import json
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import hashlib
import os
import base64

class PasswordQuestion(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(280, 129)
        self.buttonBox = QtWidgets.QDialogButtonBox(parent=Dialog)
        self.buttonBox.setGeometry(QtCore.QRect(10, 80, 251, 32))
        self.buttonBox.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.StandardButton.Cancel|QtWidgets.QDialogButtonBox.StandardButton.Ok)
        self.buttonBox.setObjectName("buttonBox")
        self.label = QtWidgets.QLabel(parent=Dialog)
        self.label.setGeometry(QtCore.QRect(10, 10, 250, 21))
        self.label.setObjectName("label")
        self.passfield = QtWidgets.QLineEdit(parent=Dialog)
        self.passfield.setGeometry(QtCore.QRect(10, 40, 251, 20))
        self.passfield.setObjectName("passfield")
        self.passfield.setEchoMode(QLineEdit.EchoMode.Password)
        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Пароль"))
        self.label.setText(_translate("Dialog", "Введите пароль, чтобы выполнить действие"))

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(241, 274)
        self.btnnewname = QtWidgets.QPushButton(parent=Dialog)
        self.btnnewname.setGeometry(QtCore.QRect(10, 50, 221, 31))
        self.btnnewname.setObjectName("btnnewname")
        self.btngeneratekey = QtWidgets.QPushButton(parent=Dialog)
        self.btngeneratekey.setGeometry(QtCore.QRect(10, 120, 221, 31))
        self.btngeneratekey.setObjectName("btngeneratekey")
        self.keylbl = QtWidgets.QLabel(parent=Dialog)
        self.keylbl.setGeometry(QtCore.QRect(10, 90, 80, 21))
        self.keylbl.setObjectName("keylbl")
        self.horizontalSlider = QtWidgets.QSlider(parent=Dialog)
        self.horizontalSlider.setGeometry(QtCore.QRect(100, 90, 130, 20))
        self.horizontalSlider.setMinimum(1)
        self.horizontalSlider.setMaximum(20)
        self.horizontalSlider.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.horizontalSlider.setObjectName("horizontalSlider")
        self.horizontalSlider.setTickPosition(QtWidgets.QSlider.TickPosition.TicksAbove)
        self.horizontalSlider.setTickInterval(1)
        self.passwordfield = QtWidgets.QLineEdit(parent=Dialog)
        self.passwordfield.setGeometry(QtCore.QRect(10, 190, 221, 31))
        self.passwordfield.setObjectName("passwordfield")
        self.passwordlbl = QtWidgets.QLabel(parent=Dialog)
        self.passwordlbl.setGeometry(QtCore.QRect(10, 160, 191, 16))
        self.passwordlbl.setObjectName("passwordlbl")
        self.passwordbtn = QtWidgets.QPushButton(parent=Dialog)
        self.passwordbtn.setGeometry(QtCore.QRect(10, 230, 221, 31))
        self.passwordbtn.setObjectName("passwordbtn")
        self.namefield = QtWidgets.QLineEdit(parent=Dialog)
        self.namefield.setGeometry(QtCore.QRect(102, 10, 131, 31))
        self.namefield.setObjectName("namefield")
        self.namelbl = QtWidgets.QLabel(parent=Dialog)
        self.namelbl.setGeometry(QtCore.QRect(10, 10, 110, 31))
        self.namelbl.setObjectName("namelbl")
        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Настройки"))
        self.btnnewname.setText(_translate("Dialog", "Новая переписка"))
        self.btngeneratekey.setText(_translate("Dialog", "Сгенерировать новый ключ"))
        self.keylbl.setText(_translate("Dialog", "Длина ключа:"))
        self.passwordlbl.setText(_translate("Dialog", "Пароль для открытия переписки:"))
        self.passwordbtn.setText(_translate("Dialog", "Задать пароль"))
        self.namelbl.setText(_translate("Dialog", "Имя получателя:"))

class SettingsWin(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        try:
            with open('settings.json') as file:
                self.settings = json.load(file)
        except Exception:
            self.settings = {
                'names': [],
                'keylength': 5,
                'password': ''
            }
        self.btnnewname.clicked.connect(self.newname)
        self.btngeneratekey.clicked.connect(self.generatekey)
        self.passwordbtn.clicked.connect(self.setpass)
        self.horizontalSlider.setValue(self.settings['keylength'])
        self.passwordfield.setText(self.settings['password'])
        self.horizontalSlider.sliderReleased.connect(self.newlength)

    def newlength(self):
        self.settings['keylength'] = self.horizontalSlider.value()

    def generatekey(self):
        global win
        win.curkey = randint(10**(self.settings['keylength']-1), 10**(self.settings['keylength'])-1)
        win.keyfield.setText(str(win.curkey))
        win.keylength = self.settings['keylength']

    def setpass(self):
        global win
        self.settings['password'] = self.passwordfield.text()
        win.password = self.settings['password']

    def newname(self):
        if len(self.namefield.text()) > 0:
            global win
            self.settings['names'].append(self.namefield.text())
            win.namebox.addItem(self.namefield.text())

    def closeEvent(self, event):
        try:
            with open('settings.json', 'w') as file:
                json.dump(self.settings, file, indent=4)
        except Exception:
            pass
        event.accept()


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.decodedtext = QtWidgets.QPlainTextEdit(parent=self.centralwidget)
        self.decodedtext.setGeometry(QtCore.QRect(10, 90, 381, 431))
        self.decodedtext.setObjectName("decodedtext")
        self.codedtext = QtWidgets.QPlainTextEdit(parent=self.centralwidget)
        self.codedtext.setGeometry(QtCore.QRect(410, 90, 381, 431))
        self.codedtext.setObjectName("codedtext")
        self.btnopt = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnopt.setGeometry(QtCore.QRect(710, 10, 75, 41))
        self.btnopt.setObjectName("pushButton")
        self.btncode = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btncode.setGeometry(QtCore.QRect(10, 60, 311, 23))
        self.btncode.setObjectName("btncode")
        self.btnclear = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnclear.setGeometry(QtCore.QRect(330, 60, 141, 23))
        self.btnclear.setObjectName("btnclear")
        self.btndecode = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btndecode.setGeometry(QtCore.QRect(480, 60, 311, 23))
        self.btndecode.setObjectName("btndecode")
        self.btnprevi = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnprevi.setGeometry(QtCore.QRect(210, 10, 60, 41))
        self.btnprevi.setObjectName("btnprevi")
        self.namebox = QtWidgets.QComboBox(parent=self.centralwidget)
        self.namebox.setGeometry(QtCore.QRect(10, 10, 191, 41))
        self.namebox.setObjectName("namebox")
        self.btnnext = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btnnext.setGeometry(QtCore.QRect(280, 10, 60, 41))
        self.btnnext.setObjectName("btnnext")
        self.keyfield = QLineEdit(parent=self.centralwidget)
        self.keyfield.setObjectName("keyfield")
        self.keyfield.setGeometry(QtCore.QRect(440, 10, 260, 41))
        self.keylbl = QLabel(parent=self.centralwidget)
        self.keylbl.setObjectName("keylbl")
        self.keylbl.setGeometry(QtCore.QRect(350, 10, 150, 41))
        self.btncopydecoded = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btncopydecoded.setGeometry(QtCore.QRect(10, 530, 381, 31))
        self.btncopydecoded.setObjectName("btncopydecoded")
        self.btncopycoded = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btncopycoded.setGeometry(QtCore.QRect(410, 530, 381, 31))
        self.btncopycoded.setObjectName("btncopycoded")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Message encryptor"))
        self.keyfield.setText(_translate("MainWindow", ""))
        self.keylbl.setText(_translate("MainWindow", "Текущий ключ:"))
        self.btnopt.setText(_translate("MainWindow", "Настройки"))
        self.btncode.setText(_translate("MainWindow", "Закодировать текст"))
        self.btnclear.setText(_translate("MainWindow", "Очистить"))
        self.btndecode.setText(_translate("MainWindow", "Раскодировать текст"))
        self.btnprevi.setText(_translate("MainWindow", "<<<"))
        self.btnnext.setText(_translate("MainWindow", ">>>"))
        self.btncopydecoded.setText(_translate("MainWindow", "Копировать текст"))
        self.btncopycoded.setText(_translate("MainWindow", "Копировать закодированный текст"))

class MainWin(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btnopt.clicked.connect(self.options)
        self.btncode.clicked.connect(self.codetext)
        self.btnclear.clicked.connect(self.clear)
        self.btndecode.clicked.connect(self.decodetext)
        self.btnprevi.clicked.connect(self.previousmessage)
        self.btnnext.clicked.connect(self.nextmessage)
        self.keyfield.textChanged.connect(self.newkey)
        self.btncopydecoded.clicked.connect(self.copydecoded)
        self.btncopycoded.clicked.connect(self.copycoded)
        self.btncode.clicked.connect(self.codetext)
        self.namebox.activated.connect(self.openchat)
        try:
            with open('settings.json') as file:
                settings = json.load(file)
                self.keylength = int(settings["keylength"])
                self.names = settings["names"]
                self.password = settings["password"]
        except Exception:
            self.keylength = 5
            self.names = ['Новая переписка']
            self.password = ''
        if not self.names:
            self.names = ['Новая переписка']
        for i in self.names:
            self.namebox.addItem(i)
        self.namebox.setCurrentIndex(0)
        self.lmessage = []
        self.curkey = randint(int('1' + '0' * (self.keylength - 1)), int('9' * self.keylength))
        self.keyfield.setText(str(self.curkey))
        self.curmessage = 0
        self.openchat()

    def openchat(self):
        if self.password:
            pass_dialog = QDialog()
            pass_ui = PasswordQuestion()
            pass_ui.setupUi(pass_dialog)
            pass_dialog.exec()
            if pass_dialog.result() == QDialog.DialogCode.Accepted:
                if pass_ui.passfield.text() == self.password:
                    self._load_chat()
                else:
                    QMessageBox.warning(self, "Ошибка", "Неверный пароль!")
                    return
            else:
                return
        else:
            self._load_chat()

    def _load_chat(self):
        try:
            with open(self.namebox.currentText() + '.txt', encoding='utf-8') as file:
                self.clear()
                self.lmessage = file.read().split('\n---___---\n')
                _ = []
                for i in self.lmessage:
                    if i != '' and '\n' in i:
                        _.append(i)
                self.lmessage = _
                if _:
                    self.curmessage = 0
                    while self.curmessage != len(self.lmessage) - 1:
                        self.nextmessage()
        except Exception:
            self.clear()


    def options(self):
        if self.password:
            pass_dialog = QDialog()
            pass_ui = PasswordQuestion()
            pass_ui.setupUi(pass_dialog)
            pass_dialog.exec()
            if pass_dialog.result() == QDialog.DialogCode.Accepted:
                if pass_ui.passfield.text() == self.password:
                    self.optwin = SettingsWin()
                    self.optwin.show()
                else:
                    QMessageBox.warning(self, "Ошибка", "Неверный пароль!")
                    return
            else:
                return
        else:
            self.optwin = SettingsWin()
            self.optwin.show()

    def codetext(self):
        try:
            plaintext = self.decodedtext.toPlainText()
            if not plaintext:
                QMessageBox.warning(self, "Предупреждение", "Введите текст для шифрования")
                return
            key = hashlib.sha256(str(self.curkey).encode()).digest()
            iv = os.urandom(16)
            cipher = Cipher(
                algorithms.AES(key),
                modes.CBC(iv),
                backend=default_backend()
            )
            encryptor = cipher.encryptor()
            padder = padding.PKCS7(algorithms.AES.block_size).padder()
            padded_data = padder.update(plaintext.encode('utf-8')) + padder.finalize()
            ciphertext = encryptor.update(padded_data) + encryptor.finalize()
            encrypted_data = iv + ciphertext
            encrypted_b64 = base64.b64encode(encrypted_data).decode('utf-8')
            self.codedtext.setPlainText(encrypted_b64)
        except Exception as e:
            QMessageBox.critical(self, "Ошибка шифрования", f"Не удалось зашифровать текст: {str(e)}")

    def decodetext(self):
        try:
            ciphertext_b64 = self.codedtext.toPlainText()
            if not ciphertext_b64:
                QMessageBox.warning(self, "Предупреждение", "Введите зашифрованный текст")
                return
            key = hashlib.sha256(str(self.curkey).encode()).digest()
            encrypted_data = base64.b64decode(ciphertext_b64)
            iv = encrypted_data[:16]
            ciphertext = encrypted_data[16:]
            cipher = Cipher(
                algorithms.AES(key),
                modes.CBC(iv),
                backend=default_backend()
            )
            decryptor = cipher.decryptor()
            padded_data = decryptor.update(ciphertext) + decryptor.finalize()
            unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
            plaintext_bytes = unpadder.update(padded_data) + unpadder.finalize()
            plaintext = plaintext_bytes.decode('utf-8')
            self.decodedtext.setPlainText(plaintext)
        except ValueError as e:
            QMessageBox.critical(self, "Ошибка дешифрования",
                                 "Неверный ключ или поврежденные данные. Проверьте ключ.")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка дешифрования", f"Не удалось расшифровать текст: {str(e)}")

    def previousmessage(self):
        if self.curmessage > 0:
            self.clear()
            self.curmessage -= 1
            text = self.lmessage[self.curmessage].split('\n')
            self.curkey = int(text[0])
            self.keyfield.setText(str(self.curkey))
            message = ''.join(text[1:])
            self.decodedtext.setPlainText(message)

    def nextmessage(self):
        if self.curmessage < len(self.lmessage)-1:
            self.clear()
            self.curmessage += 1
            text = self.lmessage[self.curmessage].split('\n')
            self.curkey = int(text[0])
            self.keyfield.setText(str(self.curkey))
            message = ''.join(text[1:])
            self.decodedtext.setPlainText(message)

    def newkey(self):
        try:
            self.curkey = int(self.keyfield.text())
        except:
            d = QMessageBox.question(self, 'Формат ключа', 'Ключ должен быть целым числом!', QMessageBox.StandardButton.Ok, QMessageBox.StandardButton.Ok)

    def copydecoded(self):
        if len(self.lmessage) == self.curmessage and str(self.curkey)+'\n'+self.decodedtext.toPlainText() not in self.lmessage:
                self.lmessage.append(str(self.curkey)+'\n'+self.decodedtext.toPlainText())
                self.curmessage += 1
        pyperclip.copy(self.decodedtext.toPlainText())

    def copycoded(self):
        if len(self.lmessage) == self.curmessage and str(self.curkey)+'\n'+self.decodedtext.toPlainText() not in self.lmessage:
            self.lmessage.append(str(self.curkey) + '\n' + self.decodedtext.toPlainText())
            self.curmessage += 1
        pyperclip.copy(self.codedtext.toPlainText())

    def clear(self):
        self.codedtext.setPlainText('')
        self.decodedtext.setPlainText('')

    def closeEvent(self, event):
        if self.lmessage:
            try:
                self.optwin.close()
            except Exception:
                pass
            reply = QMessageBox.question(
                self, 'Закрытие программы',
                'Желаете сохранить текущую переписку?',
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No | QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Yes
            )
            if reply == QMessageBox.StandardButton.Yes:
                self.save()
                event.accept()
            elif reply == QMessageBox.StandardButton.No:
                event.accept()
            else:
                event.ignore()

    def save(self):
        with open(self.namebox.currentText()+'.txt', 'w', encoding='utf-8') as file:
            file.write('\n---___---\n'.join(self.lmessage))
        try:
            self.d.close()
        except Exception:
            pass
        self.close()


def excepthook(exc_type, exc_value, exc_tb):
    tb = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
    print("Oбнаружена ошибка !:", tb)


if __name__ == '__main__':
    sys.excepthook = excepthook
    app = QApplication(sys.argv)
    win = MainWin()
    if hasattr(QtCore.Qt, 'AA_EnableHighDpiScaling'):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    if hasattr(QtCore.Qt, 'AA_UseHighDpiPixmaps'):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)
    win.show()
    sys.exit(app.exec())