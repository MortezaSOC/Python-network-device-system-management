import pandas as pd
from ip_manager import IPManager as ipm
class DeviceMonitor:
    def __init__(self,data_d):
        self.data_d=ipm(data_d)
        self.df=self.data_d.dt
    def get_online_device(self):
        return self.df[self.df["status"]=="Online"].to_dict(orient="records")
    def get_offline_device(self):
        return self.df[self.df["status"]=="Offline"].to_dict(orient="records")
    def get_device_status_summary(self):
        return self.df["status"].value_counts().to_dict()
    def get_inactive_devices(self):
        data=self.df
        data["last_seen"]=pd.to_datetime(data["last_seen"])
        time=pd.Timestamp.now()- pd.Timedelta(days=7)
        return data[data["last_seen"]<time].to_dict(orient="records")
        
        
        
        
        
    
