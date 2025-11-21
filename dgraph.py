import matplotlib.pyplot as plt
#import japanize_matplotlib
from matplotlib.font_manager import FontProperties
fp = FontProperties(fname=r'C:\WINDOWS\Fonts\meiryob.ttc', size=16)

label = ["a", "b", "c", "d", "e"]
num = [25, 10, 37, 9, 13]

plt.bar(label, num)
plt.ylim(0,40)
plt.yticks([0,10,20,30,40])
plt.xlabel('生徒', fontproperties=fp)
plt.ylabel('度数', fontproperties=fp)
plt.savefig('./bar3.png')

plt.show()