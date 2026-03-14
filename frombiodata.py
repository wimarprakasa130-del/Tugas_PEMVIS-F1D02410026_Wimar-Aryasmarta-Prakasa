import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QMessageBox, QComboBox
)
from PyQt6.QtCore import Qt


class FormBiodata(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedSize(420, 420)

        layout = QVBoxLayout()

        # Nama
        label_nama = QLabel("Nama Lengkap:")
        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan Nama Lengkap")

        # NIM
        label_nim = QLabel("NIM:")
        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")

        # Kelas (ComboBox)
        label_kelas = QLabel("Kelas:")
        self.combo_kelas = QComboBox()
        self.combo_kelas.addItems([
            "Pilih Kelas",
            "TI-4A",
            "TI-4B",
            "TI-4C",
            "TI-4D"
        ])

        # Jenis Kelamin
        label_jk = QLabel("Jenis Kelamin:")
        self.combo_jk = QComboBox()
        self.combo_jk.addItems([
            "Pilih Jenis Kelamin",
            "Laki-laki",
            "Perempuan"
        ])

        # Tombol
        btn_layout = QHBoxLayout()

        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_reset = QPushButton("Reset")

        btn_layout.addWidget(self.btn_tampil)
        btn_layout.addWidget(self.btn_reset)

        # Hasil
        self.hasil = QLabel("DATA BIODATA")
        self.hasil.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.hasil.setStyleSheet("""
        background:#dff0d8;
        padding:10px;
        border-radius:5px;
        """)

        # Layout
        layout.addWidget(label_nama)
        layout.addWidget(self.input_nama)

        layout.addWidget(label_nim)
        layout.addWidget(self.input_nim)

        layout.addWidget(label_kelas)
        layout.addWidget(self.combo_kelas)

        layout.addWidget(label_jk)
        layout.addWidget(self.combo_jk)

        layout.addLayout(btn_layout)
        layout.addWidget(self.hasil)

        self.setLayout(layout)

        # Event tombol
        self.btn_tampil.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_data)

    def tampilkan_data(self):
        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.combo_kelas.currentText()
        jk = self.combo_jk.currentText()

        # Validasi
        if nama == "" or nim == "" or kelas == "Pilih Kelas" or jk == "Pilih Jenis Kelamin":
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return

        self.hasil.setText(
            f"DATA BIODATA\n\n"
            f"Nama: {nama}\n"
            f"NIM: {nim}\n"
            f"Kelas: {kelas}\n"
            f"Jenis Kelamin: {jk}"
        )

    def reset_data(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.combo_kelas.setCurrentIndex(0)
        self.combo_jk.setCurrentIndex(0)
        self.hasil.setText("DATA BIODATA")


app = QApplication(sys.argv)
window = FormBiodata()
window.show()
sys.exit(app.exec())