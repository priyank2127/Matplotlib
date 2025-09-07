import matplotlib.pyplot as pt
moneyearneinoneday=[56,79,48]
moneyearnedinmonth=[86,69,58]
moneyearnedinyear=[50,70,40]
exam=['E1','E2','E3']
pt.plot(exam,moneyearneinoneday,marker='^',markersize=15,markeredgecolor='b',ls='dotted',linewidth=3,color='r')
pt.plot(exam,moneyearnedinmonth,marker='>',markersize=15,markeredgecolor='g',ls='dashed',linewidth=3,color='b')
pt.plot(exam,moneyearnedinyear,marker='<',markersize=15,markeredgecolor='m',ls='dashdot',linewidth=3,color='g')
pt.xlabel('Name of examination')
pt.ylabel('marks')
pt.title('result')
pt.show()