class Solution(object):
    def maximumUnits(self, boxTypes, truckSize):
        maxcapacity = 0
        maxUnits = 0
        L = sorted(boxTypes, key=lambda b: b[1], reverse=True)
        for i in range(len(L)):
            if L[i][0] <= truckSize - maxcapacity:
                maxcapacity += L[i][0]
                maxUnits += L[i][0] * L[i][1]
            else:
                maxUnits += (truckSize - maxcapacity)*L[i][1]
                
                break
        return maxUnits