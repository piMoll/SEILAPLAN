from qgis.PyQt.QtCore import QSize, Qt
from qgis.PyQt.QtGui import QPixmap
from qgis.PyQt.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QLabel,
    QLayout,
    QVBoxLayout,
    QWidget,
)


class DialogWithImage(QDialog):
    def __init__(self):
        QDialog.__init__(self)
        self.main_widget = QWidget(self)
        self.main_widget.setMinimumSize(QSize(100, 100))
        self.labelTop = QLabel()
        self.labelTop.setWordWrap(True)
        self.labelTop.hide()
        self.labelBottom = QLabel()
        self.labelBottom.setWordWrap(True)
        self.labelBottom.hide()
        self.imgContainer = QLabel()
        self.imgContainer.hide()
        self.buttonBox = QDialogButtonBox(self.main_widget)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Ok)
        self.buttonBox.accepted.connect(self.Apply)
        # Access the layout of the MessageBox to add the checkbox
        self.container = QVBoxLayout(self.main_widget)
        self.container.addWidget(self.labelTop)
        self.container.addWidget(self.imgContainer, 0, Qt.AlignmentFlag.AlignHCenter)
        self.container.addWidget(self.labelBottom)
        self.container.addWidget(self.buttonBox)
        self.container.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.container.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.setLayout(self.container)

    def Apply(self):
        self.close()

    def setLabelText(self, text: str, position: str):
        label = self.labelTop if position == "top" else self.labelBottom
        label.setText(text or "")
        label.setVisible(bool(text))

    def setImage(self, imagePath: str):
        myPixmap = QPixmap(str(imagePath))
        self.imgContainer.setPixmap(myPixmap)
        self.imgContainer.setVisible(bool(imagePath))
