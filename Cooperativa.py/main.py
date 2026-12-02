
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QTextEdit,
    QFormLayout,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QRadioButton,
    QCheckBox,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QMessageBox
)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Sistema de Registro de Socios")
ventana.resize(900, 600)
contenedor = QWidget()
columna = QVBoxLayout()
lhorizontal = QHBoxLayout()
fila_genero = QHBoxLayout()



lbl_titulo = QLabel("Sistema de registro de Socios Cooperativa Pepito")
columna.addWidget(lbl_titulo)

formulario = QFormLayout()

txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)
txt_celular = QLineEdit()

formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Apellido:"), txt_apellido)
formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Celular:"), txt_celular)


cmb_estado_civil = QComboBox()

cmb_estado_civil.addItems(
    ["Seleccionar Opciones", "Soltero", "Casado", "Divorciado", "Viudo"]
)

formulario.addRow(QLabel("Estado Civil:"), cmb_estado_civil)


rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")

fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)

formulario.addRow(QLabel("Género:"), fila_genero)


chk_terminos = QCheckBox("Acepto los términos y condiciones")


tabla = QTableWidget(0, 7)

tabla.setHorizontalHeaderLabels(
    ["Nombre", "Apellido", "Cédula", "Dirección", "Celular", "Estado Civil", "Género"]
)


def guardar():

    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    cedula = txt_cedula.text()
    celular = txt_celular.text()
    direccion = txt_direccion.toPlainText()
    estado_civil = cmb_estado_civil.currentText()

    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No especificado"

    terminos = "Sí" if chk_terminos.isChecked() else "No"

    QMessageBox.information(
        ventana,
        "Información",
        f"Datos guardados:\nNombre: {nombre}\nApellido: {apellido}\nCédula: {cedula}\nCelular: {celular}\nDirección: {direccion}\nEstado civil: {estado_civil}\nGénero: {genero}\nTérminos: {terminos}",
    )

    fila = tabla.rowCount()
    tabla.insertRow(fila)

    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(direccion))
    tabla.setItem(fila, 4, QTableWidgetItem(celular))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    tabla.setItem(fila, 6, QTableWidgetItem(genero))


def limpiar():

    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    txt_celular.clear()

    cmb_estado_civil.setCurrentIndex(0)

    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)

    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)

    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)

    chk_terminos.setChecked(False)

    QMessageBox.warning(
        ventana,
        "Advertencia",
        "Todos los campos han sido limpiados."
    )

btn_guardar = QPushButton("Guardar")
btn_guardar.clicked.connect(guardar)
lhorizontal.addWidget(btn_guardar)


btn_limpiar = QPushButton("Limpiar")
btn_limpiar.clicked.connect(limpiar)
lhorizontal.addWidget(btn_limpiar)

columna.addLayout(formulario)
columna.addWidget(chk_terminos)
columna.addLayout(lhorizontal)
columna.addWidget(tabla)


contenedor.setLayout(columna)

ventana.setCentralWidget(contenedor)

ventana.show()

sys.exit(app.exec())
