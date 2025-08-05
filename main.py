#Step-1-Importing
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

#Step 2-Data
labels=['student1','student2','student3','student4']
sugar_levels=[80, 90, 70, 60]


data=pd.DataFrame({
    "Gender":labels,
    "BloodSugar":sugar_levels
})

fig,axes=plt.subplots(1,2,figsize=(10,5))

axes[0].pie(sugar_levels,labels=labels,autopct='%2.2f%%',startangle=90)

axes[0].set_title("Students")

sns.barplot(x="Gender",y="BloodSugar",data=data,ax=axes[1])

axes[1].set_title("Students")

axes[0].set_ylabel("Students INFO")

plt.tight_layout()

plt.show()