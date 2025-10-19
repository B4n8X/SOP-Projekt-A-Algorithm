#Imports
from objects import *
import math
import random

#Class containing the map elements
class Map():
    def __init__(self, gridHeight: int, gridWidth: int):
        self.objects = []
        self.path = []
        self.openList = []
        self.closedList = []
        self.gridHeight = gridHeight
        self.gridWidth = gridWidth
        self.end: End
        self.start: Start
    
    #Runs the A* algorithm with the input of used heuristic function
    def runAlgorithm(self, heuristicFunction = 0):
        self.openList.clear()
        self.closedList.clear()
        self.path.clear()
        self.start.f = self.start.g + self.heuristic(self.start, heuristicFunction)
        self.openList.append(self.start)
        while (len(self.openList) > 0):
            currentNode = self.openList[0]
            currentIndex = 0
            for index, item in enumerate(self.openList):
                if(item.f < currentNode.f):
                    currentNode = item
                    currentIndex = index
            if(type(currentNode) == End):
                return self.constructPath(currentNode)
            self.openList.pop(currentIndex)
            self.closedList.append(currentNode)
            for neighbor in self.neighbors(currentNode):
                if neighbor not in self.closedList:
                    neighbor.g = currentNode.g + 1
                    neighbor.f = neighbor.g + self.heuristic(neighbor, heuristicFunction)
                    if neighbor not in self.openList:
                        neighbor.parent = currentNode
                        self.openList.append(neighbor)
        return False
    
    #Find and return node neighbors
    def neighbors(self, currentNode):
        neighbors = []
        for newPosition in [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
            nodePosition = (currentNode.position[0] + newPosition[0], currentNode.position[1] + newPosition[1])
            if nodePosition[0] > self.gridWidth-1 or nodePosition[0] < 0 or nodePosition[1] > self.gridHeight-1 or nodePosition[1] < 0:
                continue
            if (type(self.objects[nodePosition[0]+(nodePosition[1]*16)]) == Wall):
                continue
            neighbors.append(self.objects[nodePosition[0]+(nodePosition[1]*16)])
        return neighbors

    #Find and create the shortest path
    def constructPath(self, node):
        current = node
        while current.parent is not None:
            self.path.append(current.position)
            current = current.parent
        return self.path
    
    #Calculate the heuristic value
    def heuristic(self, node, heuristic):
        dx = abs(node.posx - self.end.posx)
        dy = abs(node.posy - self.end.posy)
        match heuristic:
            case 2: 
                return (dx ** 2 + dy ** 2) #Euclidean Distance Squared
            case 1:
                return math.sqrt(dx ** 2 + dy ** 2) #Euclidean Distance
            case 0:
                return (dx + dy) + (math.sqrt(2) - 2 * 1) * min(dx, dy) #Diagonal Distance

    #Generate the objects in the map using random numbers
    def generateMap(self):
        self.objects.clear()
        self.start = Start(0,0)
        self.objects.append(self.start)
        for i in range(1, self.gridHeight*self.gridWidth - 1):
            Random = random.randint(1, 100)
            if(Random <= 40):
                self.objects.append(Wall(i % self.gridWidth, math.floor((1/self.gridWidth)*i)))
            elif(Random > 40 and Random <= 100):
                self.objects.append(Open(i % self.gridWidth, math.floor((1/self.gridWidth)*i)))
        self.end = End(self.gridWidth-1, self.gridHeight-1)
        self.objects.append(self.end)
        print(len(self.objects))