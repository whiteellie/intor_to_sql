import pandas as pd

url = (
    "https://www.waterqualitydata.us/data/Result/search?"
    "countycode=US%3A06%3A067&characteristicName=pH&mimeType=csv&zip=no"
)

df = pd.read_csv(url)
df.head()
