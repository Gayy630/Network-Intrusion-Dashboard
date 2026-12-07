import csv
from models import OOP, FlowRecord

#insert features
config= OOP()
clean_rows=[]
bad_rows=0
files=["Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv",
       "Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
       "Friday-WorkingHours-Morning.pcap_ISCX.csv", 
       "Monday-WorkingHours.pcap_ISCX.csv", 
       "Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv",
       "Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv",
       "Tuesday-WorkingHours.pcap_ISCX.csv",
       "Wednesday-workingHours.pcap_ISCX.csv"]
for file_name in files:
    filepath= "data/" + file_name
    with open (filepath, "r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.DictReader(f)

        clean_headers=[]
        for col in reader.fieldnames:
            clean_headers.append(col.strip())
        reader.fieldnames=clean_headers

        for row in reader:
            raw_label= row.get("Label")
            if raw_label is None:
                raw_label="" 
            clean_label= raw_label.replace("\ufffd", " ")
            clean_label= clean_label.strip().lower()

            if clean_label=="":
                bad_rows+=1
                continue

            item= {}
            for col in config.feature:
                raw_val=row.get(col)
                if raw_val is None:
                 raw_val=""
                clean_val= raw_val.strip().lower()
                bad_words = ["", "nan", "infinity", "-infinity", "inf", "-inf"]
                if clean_val in bad_words:
                 break
                try:
                 number = float(clean_val)
                 item[col] = number
                except ValueError:
                 break
            if len(item) == len(config.feature):
             record = FlowRecord (clean_label,item)
             clean_rows.append(record.to_dict())
            else:
             bad_rows=bad_rows+1
headers = ["label"] + config.feature

with open(config.clean_csv, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(clean_rows)
print("clean rows:", len(clean_rows))
print("bad rows: ", bad_rows)