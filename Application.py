
import pandas as pd
from functools import reduce

df=pd.DataFrame({"id": [1, 2, 3, 4],
      "name": ["Ali", "Mariem", "Salah", "Mohamed"],
      "age": [32, 25, 30, 19], 
        "RevenuAnnuel": ["20000", "50000", "30000", "70000"]}

)

print(df['age'].apply(lambda x: x + 1))
df['RevenuMensuel'] = df['RevenuAnnuel'].map(lambda x: int(x) / 12)
print(df)
df['Genre'] = df['name'].apply(lambda x: "Feminin" if x == "Mariem" else "Masculin")
print(df)
print(reduce(lambda x, y: int(x) + int(y), df["RevenuAnnuel"]))
print(list(filter(lambda x: x > 19, df['age'])))