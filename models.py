class OOP:
    def __init__(self):
        self.clean_csv="output/cleaned_data.csv"
        self.bg_color="#12161f"
        self.benign_color="#3ad5f4b0"
        self.attack_color="#ff4d6d"
        self.feature = [
    "Destination Port", "Flow Duration", "Total Fwd Packets", "Total Backward Packets",
    "Flow Bytes/s", "Flow Packets/s", "Fwd Packet Length Mean", "Bwd Packet Length Mean",
    "SYN Flag Count", "ACK Flag Count", "Down/Up Ratio", "Average Packet Size",
    "Active Mean", "Idle Mean"
]

class FlowRecord:
    def __init__(self,label,metrics):
        self.label=label
        self.metrics=metrics
    def is_attack(self):
        return self.label != "benign"
    def to_dict(self):
        row = {"label": self.label}
        for col in self.metrics:
          row[col] = self.metrics[col]
        return row