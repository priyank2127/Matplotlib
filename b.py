import matplotlib.pyplot as pt
Phy=[56,79,48,97,26]
Chem=[86,69,58,90,66]
Bio=[50,70,40,80,46]
math=[38,46,57,68,79]
eng=[34,56,67,89,73]
exam=['E1','E2','E3','E4','E5']
pt.plot(exam,Phy,marker='^',markersize=15,markeredgecolor='b',ls='dotted',linewidth=3,color='r')
pt.plot(exam,Chem,marker='>',markersize=15,markeredgecolor='g',ls='dashed',linewidth=3,color='b')
pt.plot(exam,Bio,marker='<',markersize=15,markeredgecolor='m',ls='dashdot',linewidth=3,color='g')
pt.plot(exam,math,marker='<',markersize=15,markeredgecolor='y',ls='dashdot',linewidth=3,color='k')
pt.plot(exam,eng,marker='<',markersize=15,markeredgecolor='c',ls='dashdot',linewidth=3,color='y')
pt.xlabel('Name of examination')
pt.ylabel('marks')
pt.title('result')
pt.show()