import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QFrame
)
from PySide6.QtGui import QFont # Para estilizar a fonte
from PySide6.QtCore import Qt  # Para alinhamento


class AppBrinquedo(QWidget):
  

  def __init__ (self): 
   super().__init__()

   self.setWindowTitle("TelaInicial")
   self.setGeometry(400,400,400,400) 
 
  self.initUI() 

  def initUI (self) :

    self.labelTitulo = QLabel("BrinquedosPOO") 
    self.labelTitulo.setFont("Arial")
    self.labelTitulo.setAlignment(Qt.Aligncenter)

 

    Layou
  
       

