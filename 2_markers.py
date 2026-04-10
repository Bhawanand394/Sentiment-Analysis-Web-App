'''# we can use argument marker to empasize each points with specified marker


import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints, marker = 'o')
plt.show()

# formate strings "fmt" - marker|line|color

import matplotlib.pyplot as plt
import numpy as np

ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints, 'o:r')
plt.show()

# line reference
# - solid line
# : dotted line
# -- dashed line
# -. dashline/dotted line

# color refernce
# r red
# g green 
# b blue
# c cyan
# m magneta
# y yellow
# k black
# w white

# marker size - ms

import matplotlib.pyplot as plt
import numpy as np
ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints, marker = 'o', ms = 20)
plt.show()

# marker edge color - mec

import matplotlib.pyplot as plt
import numpy as np
ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints, marker = 'o', ms = 20, mec = 'r')
plt.show()'''

# marker edge color - mfc

import matplotlib.pyplot as plt
import numpy as np
ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints, marker = 'o', ms = 20, mec = 'y',mfc = 'g')
plt.show()