import pandas as pd
from device_loader import DeviceLoader as dl
class DeviceManager:
    def __init__(self,data_m):
        self.data_m=dl(data_m)
    def type_check(self,type):
        if not isinstance(type,str):
            raise TypeError("data type must be a str")
    def get_deviec_id(self,id:str):
        self.type_check(id)
        data=self.data_m.data_load()
        d_id=data[data["device_id"]==id]
        if d_id.empty:
            print(f"device_id not found:{id}")
            return None
        return d_id.to_dict(orient="records")
    def filter_by_device_type(self,type:str):
        self.type_check(type)
        data=self.data_m.data_load()
        data_t=data[data["device_type"]==type]
        if data_t.empty:
            print(f"device_type not found:{type}")
            return None
        return data_t.to_dict("records")
    def filter_by_status(self,status:str):
        data=self.data_m.data_load()
        self.type_check(status)
        data_st=data[data["status"]==status]
        if data_st.empty:
            print(f"status not found:{status}")
            return None
        return data_st.to_dict("records")
    def add_device(self,d_id=dict):
        if not isinstance(d_id,dict):
            raise TypeError("data type must be a dict")
        data=self.data_m.data_load()
        id_=str(d_id.get("device_id",None))
        filter_id=data[data["device_id"]==id_]
        if not filter_id.empty:
            print(f"{id_} not already now in list")
            return filter_id
        new_row=pd.DataFrame([d_id])
        result=pd.concat([new_row,data],ignore_index=False)
        result.to_csv(self.data_m.data_a,index=False)
        print("device_id successfully save in dataframe")
        return result
    def remove_device(self,device_id=str):
        self.type_check(device_id)
        df=self.data_m.data_load()
        dt=df[df["device_id"]==device_id]
        if dt.empty:
            print(f"deivce_id not found:{device_id}")
            return None
        df=df.drop(dt.index,axis=0)
        df.to_csv(self.data_m.data_a,index=False)
        print(f"{device_id} successfully removed")
        return df
        
              
        
    


#a={"device_id":"DEV-051","device_name":"Core-Router-01","device_type":"Router",
   #"ip_address":"192.168.1.1","mac_address":"02:1A:2B:3C:4D:01","location":"Server Room",
   #"status":"Online","operating_system":"Cisco IOS","last_seen":"2026-12-10 17:55:00"}

        