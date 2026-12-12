import pandas as pd
class DeviceLoader:
    def __init__(self,data_a):
        self.data_a=data_a
        if not isinstance(self.data_a,str):
            raise TypeError("file path should be a str")
        if not self.data_a.endswith(".csv"):
            raise ValueError("data type must be a csv file")
    def __repr__(self):
        return f"DeviceLoader with data_a:{self.data_a}"
    def data_load(self)-> pd.DataFrame:
        try:
            data=pd.read_csv(self.data_a,usecols=["device_id","device_name","device_type",
            "ip_address","mac_address","location","status","operating_system","last_seen"])
        except FileNotFoundError:
            print(f"file not found in this path:{self.data_a}")
            return pd.DataFrame()
        except PermissionError:
            print(f"file is open or denied access:{self.data_a}")
            return pd.DataFrame()
        return data.loc[:,~data.columns.str.contains("^Unnamed")]
    def data_info(self) -> pd.Series:
        return self.data_load().info()
