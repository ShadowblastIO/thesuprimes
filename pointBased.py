import math

slices = 100
coneRadius = 962
slicePointDist = 962/100

class point():
    x = 0;
    y = 0;
    z = 0;
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def GetInterPointDistance(self, point):
        deltaX = self.x - point.x
        deltaY = self.y - point.y
        deltaZ = self.z - point.z
        dist1Sq = (deltaX**2)+(deltaY**2)
        dist2 = math.sqrt((deltaZ**2)+(dist1Sq))
        return dist2

class Slice():
    y = 0;
    points = []
    def __init__(self, x, maxY, maxZ, points):
        for i in range(0, points):
            pointY = maxY - (maxY*i*(1/points))
            pointZ = 0 + (maxZ*i*(1/points))
            newPoint = point(x, pointY, pointZ)
            self.points.append(newPoint)

    def printPoints(self):
        pointCoords = []
        for myPoint in self.points:
            pointCoords.append([myPoint.x, myPoint.y, myPoint.z])
        print(pointCoords)


def main():
    point1 = point(2,3,4)
    point2 = point(3,4,5)
    print(point1.GetInterPointDistance(point2))
    slice1 = Slice(2, 450, 600, 10)
    slice1.printPoints()

if __name__ == "__main__":
    main()