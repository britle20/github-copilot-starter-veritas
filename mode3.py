import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sample.csv')

plt.figure(figsize=(8, 5))
plt.bar(df['activity'], df['hours'], color='steelblue')
plt.title('My Day')
plt.xlabel('Activity')
plt.ylabel('Hours')
plt.tight_layout()
plt.savefig('mode3.png')
print("Saved mode3.png")

