# import math
# import random  #these all are not library these all are modules and import math,import random etc are built-in modules 

#we already a module mathutlis.py
import mathutlis #now we can access all functions of this file i.e module
print(mathutlis.add(10,20)) #30

from mathutlis import add ,sub# so we will use only access i.e importing add function 
print(add(10,20)) #now we can call direct add without using mathutilis #30

from mathutlis import * #all function can call add, sub without mathutilis
print(add(10,20)) #30
print(sub(40,50)) #-10

#A module is a simple python file(.py) , it contains code-Functions,classes , variables that you can reuse.. 

#now let 
#from my_package import myutilis,strutilis , here my_package is folder(i.e a package ) and inside them 2 modules (myutilitis,strutilis) so we imported bth modules 
#from my_package.myutilis import add #specific method imported from a modules #here add a method inside myutilis modules 
#from my_package.strutilis import to_upper 
#we use it for clean and organize the code
#used in mostly in backend and Django 
#maintainace become easy 
#increase code readability 
#so many packages and modules are inbuilt  module lt which we use mostly 
#NumPy, Pandas, and Matplotlib , seaborn  all are packages i.e these all are core Python libraries used extensively in data science and scientific computing
#so note that math,random etc these all are built-in modules and exists here and we use it generally by import also  but NumPy, Pandas, and Matplotlib (data size was so very big , so prople have failed to do it to builtin , so when we download pythontoh chhota hota ahai python download )
#so to download NumPy, Pandas, and Matplotlib  take more time in dowanloading due to big data size , #Anaconda is an environment which take  900mb size 
#An Anaconda environment is an isolated directory that contains a specific collection of software packages, including a Python or R interpreter, libraries (like pandas, NumPy, or scikit-learn), and their dependencies. It uses the conda package and environment manager to prevent conflicts between different projects and ensure reproducibility
#Seaborn is a powerful Python library built on top of Matplotlib for creating attractive and informative statistical graphics. It is designed to work seamlessly with Pandas data structures, allowing you to visualize complex datasets with minimal code



#For deep learning->Tensor flow package,pyTorch 
#PyTorch is an open-source, Python-based deep learning framework 
#these all are packages were developed using python
#And see kaise aaj har chiz pe char chand laga rahi python 
