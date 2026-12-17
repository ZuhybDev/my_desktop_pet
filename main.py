import sys
from PySide6.QtWidgets import (
    QGraphicsScene,
    QGraphicsView,
    QGraphicsItem,
    QGraphicsRectItem,
    QGraphicsEllipseItem,
    QApplication
)
import time
from PySide6 import QtCore
from PySide6.QtGui import QBrush, QPen
import random

app = QApplication(sys.argv)

# Defining a scene rect of 400x200, with its origin at 0,0.
# If we don't set this on creation, we can set it later with .setSceneRect
scene = QGraphicsScene(0, 0, 400, 200)

# Draw a rectangle item, setting the dimensions.
rect = QGraphicsRectItem(0, 0, 200, 50)

# Set the origin (position) of the rectangle in the scene.
rect.setPos(50, 20)

# timer to modify the rect
timer = QtCore.QTimer()

for i in range(10):
    print("Number: ", i)
    time.sleep(2)


# Define the brush (fill).
brush = QBrush(QtCore.Qt.GlobalColor.red)
rect.setBrush(brush)

# Define the pen (line)
pen = QPen(QtCore.Qt.GlobalColor.cyan)
pen.setWidth(10)
rect.setPen(pen)

ellipse = QGraphicsEllipseItem(0, 0, 100, 100)
ellipse.setPos(75, 30)

brush = QBrush(QtCore.Qt.GlobalColor.blue)
ellipse.setBrush(brush)

pen = QPen(QtCore.Qt.GlobalColor.green)
pen.setWidth(5)
ellipse.setPen(pen)

# Add the items to the scene. Items are stacked in the order they are added.
scene.addItem(ellipse)
scene.addItem(rect)

ellipse.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)
rect.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)

view = QGraphicsView(scene)
view.show()
app.exec()
