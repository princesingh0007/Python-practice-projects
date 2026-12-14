    
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont,QIcon
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
        def __init__(self):
                super().__init__()
                self.setWindowTitle("Bhang bossda gui")
                self.setGeometry(700,300,500,500)
                self.setWindowIcon(QIcon("download.jpg"))


                label = QLabel("Hello",self)
                label.setFont(QFont("Times new roman",40))
                label.setGeometry(0,0,500,100)
                label.setStyleSheet("color:#292929;"
                                    "background-color:#89CFF0;"
                                    "font-weight: bold;" 
                                    "font-style:italic;"
                                    "text-decoration:Underline;")
                

                label.setAlignment(Qt.AlignCenter)
    
    

def main():
        app = QApplication(sys.argv)
        window =MainWindow()
        window.show()
        sys.exit(app.exec_())


if __name__ =="__main__":
        main()
