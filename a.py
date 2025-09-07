import matplotlib.pyplot as pt
names=['Yasa','Daiman','Rudra','Veer','Ronak','Usra','Mann']
ages=[16,20,42,10,80,54,61]
pt.plot(ages)
pt.plot(names,ages)
pt.xlabel('Name of Person')
pt.ylabel('Age of person')
pt.title('Name Vs Age')
pt.show()