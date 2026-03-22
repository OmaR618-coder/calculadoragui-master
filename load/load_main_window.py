from PyQt5 import QtWidgets,uic
from clases.integracion_num import Integracion #Importamos por que esta en otro archivo

class IntegrarNums(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/main_window.ui",self)
        self.show()
        
        self.boton_calcular.clicked.connect(self.botonCalcClick)

    def botonCalcClick(self):
        x=int(self.input_x.text())
        dof=int(self.input_dof.text())
        calculadora = Integracion(x,dof)
        calculadora.iterar
        self.label_resultado.setText(str(calculadora.iterar))
    
        