import ipaddress
from device_manager import DeviceManager as dm
class IPManager:
    def __init__(self,data):
        self.data=dm(data)
        self.dt=self.data.data_m.data_load()
    def finde_duplicate_ips(self):
        df=self.dt.groupby("ip_address")["device_id"].agg(list)
        return {k:v for k,v in df.to_dict().items() if len(v)>1}
    def validator_ip_address(self):
        ips=self.dt["ip_address"].to_list()
        invalid_ips=[]
        for ip in ips:
            try:
                ipaddress.ip_address(ip)
            except ValueError:
                invalid_ips.append(ip)
        return invalid_ips
    def get_ip_usage(self):
        result=self.dt["ip_address"].value_counts()
        return result[result>1].to_dict()
        
            
                
