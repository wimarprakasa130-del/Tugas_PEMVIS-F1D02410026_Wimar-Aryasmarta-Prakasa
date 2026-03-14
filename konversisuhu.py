import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt6.QtCore import Qt


class KonversiSuhu(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Konversi Suhu")
        self.setFixedSize(350, 250)

        layout = QVBoxLayout()

        judul = QLabel("KONVERSI SUHU")
        judul.setAlignment(Qt.AlignmentFlag.AlignCenter)
        judul.setStyleSheet("font-size:20px; font-weight:bold; background-color: #2196F3; color: white; padding: 10px; border-radius: 5px;")

        self.input_celsius = QLineEdit()
        self.input_celsius.setPlaceholderText("Masukkan suhu Celsius")

        btn_layout = QHBoxLayout()

        self.btn_f = QPushButton("Fahrenheit")
        self.btn_k = QPushButton("Kelvin")
        self.btn_r = QPushButton("Reamur")

        btn_layout.addWidget(self.btn_f)
        btn_layout.addWidget(self.btn_k)
        btn_layout.addWidget(self.btn_r)

        self.hasil = QLabel("Hasil Konversi:")
        self.hasil.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.hasil.setStyleSheet("font-size:16px;background-color: #f0f0f0; padding: 10px;  border-radius: 5px;")

        layout.addWidget(judul)
        layout.addWidget(self.input_celsius)
        layout.addLayout(btn_layout)
        layout.addWidget(self.hasil)

        self.setLayout(layout)

        self.btn_f.clicked.connect(self.ke_fahrenheit)
        self.btn_k.clicked.connect(self.ke_kelvin)
        self.btn_r.clicked.connect(self.ke_reamur)

    def ambil_input(self):
        try:
            return float(self.input_celsius.text())
        except ValueError:
            QMessageBox.warning(self, "Error", "Input harus berupa angka!")
            return None

    def ke_fahrenheit(self):
        c = self.ambil_input()
        if c is not None:
            hasil = (c * 9/5) + 32
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Fahrenheit")

    def ke_kelvin(self):
        c = self.ambil_input()
        if c is not None:
            hasil = c + 273.15
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Kelvin")

    def ke_reamur(self):
        c = self.ambil_input()
        if c is not None:
            hasil = c * 4/5
            self.hasil.setText(f"{c} Celsius = {hasil:.2f} Reamur")


app = QApplication(sys.argv)
window = KonversiSuhu()
window.show()
sys.exit(app.exec())