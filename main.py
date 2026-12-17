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
import pymunk

app = QApplication(sys.argv)


# Defining a scene rect of 400x200, with its origin at 0,0.
scene = QGraphicsScene(0, 0, 400, 200)

rect = QGraphicsRectItem(0, 0, 200, 50)

rect.setPos(50, 20)

brush = QBrush(QtCore.Qt.GlobalColor.cyan)
rect.setBrush(brush)

# init pymunk lib
space = pymunk.Space()
space.gravity = 0,-981

def draw_object(space, radius, mass):
    body = pymunk.Body()
    body.position = (300, 300)
    shape = pymunk.Circle(body, radius)
    shape.mass = mass
    shape.color = (255, 0, 0,100)
    space.add(body, shape)
 
    return shape



scene.addItem(rect)
rect.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)


view = QGraphicsView(scene)
view.show()
app.exec()
