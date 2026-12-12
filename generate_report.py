import json
from device_monitor import DeviceMonitor as dm
class ReportGenerator:
    def __init__(self,input_data,output_data):
        self.input_data=dm(input_data)
        self.output_data=output_data
    def generate_Summary(self):
        return {
            "total_system":int(self.input_data.df.shape[0]),
            "duplicate_ips":self.input_data.data_d.finde_duplicate_ips(),
            "validator_ip_address":self.input_data.data_d.validator_ip_address(),
            "usage_ips":self.input_data.data_d.get_ip_usage(),
            "online_deivces":self.input_data.get_online_device(),
            "offline_devices":self.input_data.get_offline_device(),
            "device_status_summary":self.input_data.get_device_status_summary(),
            "inactive_devices":self.input_data.get_inactive_devices()
        }
    def export_json(self):
        gs=self.generate_Summary()
        if not self.output_data.endswith(".json"):
            raise ValueError("data type must be a json file")
        try:
            with open(self.output_data,"w") as f:
                json.dump(gs,f,indent=4,default=str)
        except FileNotFoundError:
            print("file not found in this path")
            return self.output_data
        except PermissionError:
            print("denied access")
            return self.output_data
        return "data successfully save to json file"
r1=ReportGenerator("network_device_inventory.csv","report_management_system.json")
print(r1.export_json())