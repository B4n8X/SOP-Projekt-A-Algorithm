#Imports
from objects import Object, Start, End, Wall, Open
from map import Map
import sys
from PyQt6.QtCore import *
from PyQt6.QtWidgets import  *
from PyQt6.QtGui import *

app = QApplication(sys.argv)

#MainWindow class containing UI elements
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        #Constants and variables
        self.WIDTH = 400
        self.HEIGHT = 400
        self.state = 1

        self.map = Map(15, 16)

        #UI Elements
        self.button1 = QPushButton()
        self.button1.setText("Generér map")
        self.button1.clicked.connect(lambda: self.buttonClicked(1))

        self.button2 = QPushButton()
        self.button2.setText("Start algoritme")
        self.button2.clicked.connect(lambda: self.buttonClicked(2))
        self.button2.hide()

        self.label = QLabel()
        self.label.setText("Vælg heuristisk formel:")
        self.dropdown = QComboBox()
        self.dropdown.addItem("Diagonal Distance")
        self.dropdown.addItem("Euclidean Distance")
        self.dropdown.addItem("Euclidean Distance Squared")

        #Setting Window and UI geometries
        self.label.setParent(self)
        self.button2.setParent(self)
        self.dropdown.setParent(self)
        self.button1.setParent(self)
        self.button1.setGeometry(10, 25, 100, 25)
        self.button2.setGeometry(300, 0, 100, 25)
        self.label.setGeometry(10, 55, 150, 20)
        self.dropdown.setGeometry(10, 75, 175, 25)
        self.setGeometry(100,100,self.WIDTH,self.HEIGHT)
        self.setMaximumSize(400, 400)
        self.setMinimumSize(400, 400)
        self.setWindowTitle("Korteste rute med A*-algoritmen")
    
    #Painter that will paint grid and path etc.
    def paintEvent(self, a0 = QPaintEvent | None) -> None:
        if(self.state == 0):
            painter = QPainter()
            painter.begin(self)
            painter.setPen(QPen(QColor(0,0,0)))
            painter.setBrush(QBrush(QColor(255,255,255)))

            #Paint visited nodes
            for i in range(int(len(self.map.openList))):
                painter.setBrush(QBrush(QColor(255,165,0)))
                painter.drawRect(QRect(self.map.objects[self.map.openList[i].posx+(self.map.openList[i].posy*16)].posx*25, 
                                       (self.map.objects[self.map.openList[i].posx+(self.map.openList[i].posy*16)].posy*25)+25,25,25))

            for i in range(int(len(self.map.closedList))):
                painter.setBrush(QBrush(QColor(255,165,0)))
                painter.drawRect(QRect(self.map.objects[self.map.closedList[i].posx+(self.map.closedList[i].posy*16)].posx*25, 
                                       (self.map.objects[self.map.closedList[i].posx+(self.map.closedList[i].posy*16)].posy*25)+25,25,25))

            #Paint path
            for i in range(int(len(self.map.path))):
                painter.setBrush(QBrush(QColor(0,128,0)))
                painter.drawRect(QRect(self.map.objects[self.map.path[i][0]+(self.map.path[i][1]*16)].posx*25, 
                                       (self.map.objects[self.map.path[i][0]+(self.map.path[i][1]*16)].posy*25)+25,25,25))
            
            #Paint all nodes white
            if(self.clear):
                for i in range(int(len(self.map.objects))):
                    painter.setPen(QPen(QColor(0,0,0)))
                    painter.setBrush(QBrush(QColor(255,255,255)))
                    painter.drawRect(QRect(self.map.objects[i].posx*25,(self.map.objects[i].posy*25)+25,25,25))
                self.clear = False

            #Draw grid
            for i in range(int(self.WIDTH/25)):
                line = QLine()
                point1 = QPoint(25*i, 25)
                point2 = QPoint(25*i, 400)
                line.setP1(point1)
                line.setP2(point2)
                painter.drawLine(line)
            
            for i in range(int(self.HEIGHT/25)):
                line = QLine()
                point1 = QPoint(0, 25+(25*i))
                point2 = QPoint(400, 25+(25*i))
                line.setP1(point1)
                line.setP2(point2)
                painter.drawLine(line)

            #Draw Walls, Start and End nodes
            for i in range(len(self.map.objects)):
                if(type(self.map.objects[i]) == Start):
                    painter.setBrush(QBrush(QColor(0, 255, 0)))
                    painter.drawRect(QRect(self.map.objects[i].posx*25,(self.map.objects[i].posy*25)+25,25,25))
                elif(type(self.map.objects[i]) == Wall):
                    painter.setBrush(QBrush(QColor(128,128,128)))
                    painter.drawRect(QRect(self.map.objects[i].posx*25,(self.map.objects[i].posy*25)+25,25,25))
                elif(type(self.map.objects[i]) == End):
                    painter.setBrush(QBrush(QColor(255,0,0)))
                    painter.drawRect(QRect(self.map.objects[i].posx*25,(self.map.objects[i].posy*25)+25,25,25))
            return super().paintEvent(a0)
        #Clears the screen to white
        elif(self.state == 1):
            painter = QPainter()
            painter.begin(self)
            painter.setPen(QPen(QColor(0,0,0)))
            painter.drawRect(QRect(-1,-1, 500, 500))
        
    #Called when a button is clicked
    def buttonClicked(self, button):
        if(button == 1):
            if(self.state == 1):
                self.state = 0
                self.clear = True
                self.update()
                self.map.generateMap()
                self.label.hide()
                self.button2.show()
                self.button1.setText("Tilbage")
                self.button1.setGeometry(0,0,100,25)
                self.dropdown.setGeometry(150, 0, 100, 25)
            elif(self.state == 0):
                self.state = 1
                self.update()
                self.button1.setText("Generér map")
                self.button1.setGeometry(10, 25, 100, 25)
                self.button2.hide()
                self.label.show()
                self.dropdown.setGeometry(10, 75, 175, 25)
        elif(button == 2):
            if(self.state == 0):
                self.update()
                print(self.map.runAlgorithm(self.dropdown.currentIndex()))

window = MainWindow()
window.show()

app.exec()