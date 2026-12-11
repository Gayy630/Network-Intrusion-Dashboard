# Network Intrusion Flow Dashboard

Offline descriptive analysis of labeled CIC-IDS2017 flow CSVs. These summaries describe observed associations and do not establish causes.

## Class distribution

| Label | Flows | Percent |
|---|---:|---:|
| Benign | 2273097 | 80.300% |
| DoS Hulk | 231073 | 8.163% |
| PortScan | 158930 | 5.614% |
| DDoS | 128027 | 4.523% |
| DoS GoldenEye | 10293 | 0.364% |
| FTP-Patator | 7938 | 0.280% |
| SSH-Patator | 5897 | 0.208% |
| DoS slowloris | 5796 | 0.205% |
| DoS Slowhttptest | 5499 | 0.194% |
| Bot | 1966 | 0.069% |
| Web Attack Brute Force | 1507 | 0.053% |
| Web Attack XSS | 652 | 0.023% |
| Infiltration | 36 | 0.001% |
| Web Attack Sql Injection | 21 | 0.001% |
| Heartbleed | 11 | 0.000% |

## Benign vs attack-labeled statistics

Statistics exclude records with an invalid required analysis feature. Standard deviation is population SD. Percentiles are NumPy percentiles.

### Benign

| Feature | N | Mean | Median | Std | Min | P25 | P75 | P95 | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Flow Duration | 2273097 | 11220820.773566196 | 30996.0 | 30123148.738804553 | -13.0 | 174.0 | 452186.0 | 113326991.3999999 | 119999998.0 |
| Total Fwd Packets | 2273097 | 10.654173139113729 | 2.0 | 836.5354387788631 | 1.0 | 2.0 | 4.0 | 21.0 | 219759.0 |
| Total Backward Packets | 2273097 | 12.13863640662937 | 2.0 | 1112.9889787025993 | 0.0 | 1.0 | 2.0 | 19.0 | 291922.0 |
| Flow Bytes/s | 2271320 | 1779841.5562736208 | 5149.77255185615 | 28143716.64261189 | -261000000.0 | 127.822011 | 260869.5652 | 3000000.0 | 2071000000.0 |
| Flow Packets/s | 2271320 | 64778.594070671155 | 122.5264964 | 239219.50450382137 | -2000000.0 | 14.545597275 | 21390.37433 | 565217.3913 | 4000000.0 |
| Fwd Packet Length Mean | 2273097 | 66.3960642358881 | 37.0 | 204.2561365793971 | 0.0 | 6.0 | 51.0 | 153.7073171 | 4672.0 |
| SYN Flag Count | 2273097 | 0.054886351088404936 | 0.0 | 0.22775829195136954 | 0.0 | 0.0 | 0.0 | 1.0 | 1.0 |
### Attack-labeled

| Feature | N | Mean | Median | Std | Min | P25 | P75 | P95 | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Flow Duration | 557646 | 29316807.851065014 | 317768.5 | 42278421.01179051 | 0.0 | 49.0 | 84196315.25 | 99984452.5 | 119995180.0 |
| Total Fwd Packets | 557646 | 4.090532344892638 | 3.0 | 18.457361458359856 | 1.0 | 1.0 | 6.0 | 9.0 | 5523.0 |
| Total Backward Packets | 557646 | 3.281282390620573 | 1.0 | 16.595063036789732 | 0.0 | 1.0 | 6.0 | 7.0 | 5525.0 |
| Flow Bytes/s | 556556 | 315883.42808269133 | 144.37097215 | 13594267.235546183 | 0.0 | 117.73760775 | 113207.5472 | 320000.0 | 1980000000.0 |
| Flow Packets/s | 556556 | 95649.07914318374 | 24.825428975 | 307529.587291787 | 0.016717574 | 0.16370590825 | 40816.32653 | 666666.6667 | 3000000.0 |
| Fwd Packet Length Mean | 557646 | 24.80074392806901 | 6.0 | 65.85858530430257 | 0.0 | 0.0 | 44.125 | 97.6590909125 | 5940.857143 |
| SYN Flag Count | 557646 | 0.012043482782984187 | 0.0 | 0.10907995831242397 | 0.0 | 0.0 | 0.0 | 0.0 | 1.0 |

## Attack category comparison: DoS Hulk vs PortScan

| Feature | Category | N | Median | P95 |
|---|---|---:|---:|---:|
| Flow Duration | DoS Hulk | 230124 | 8.49443e+07 | 1.00608e+08 |
| Total Fwd Packets | DoS Hulk | 230124 | 6 | 9 |
| Total Backward Packets | DoS Hulk | 230124 | 6 | 7 |
| Flow Bytes/s | DoS Hulk | 230124 | 121.169 | 34481.6 |
| Flow Packets/s | DoS Hulk | 230124 | 0.162737 | 1e+06 |
| Fwd Packet Length Mean | DoS Hulk | 230124 | 46.375 | 118.333 |
| SYN Flag Count | DoS Hulk | 230124 | 0 | 0 |
| Flow Duration | PortScan | 158804 | 47 | 90 |
| Total Fwd Packets | PortScan | 158804 | 1 | 1 |
| Total Backward Packets | PortScan | 158804 | 1 | 1 |
| Flow Bytes/s | PortScan | 158804 | 139535 | 500000 |
| Flow Packets/s | PortScan | 158804 | 42553.2 | 153846 |
| Fwd Packet Length Mean | PortScan | 158804 | 0 | 2 |
| SYN Flag Count | PortScan | 158804 | 0 | 0 |

The table and plot compare observed distributions for DoS Hulk and PortScan. Differences are descriptive and do not imply causal relationships.

## Data quality

See [data_quality_report.md](data_quality_report.md) and [data_quality_anomalies.csv](data_quality_anomalies.csv).

## Visualizations

![Class distribution](01_class_distribution.png)
![Benign versus attack](02_benign_vs_attack.png)
![Attack categories](03_attack_comparison.png)
![Flow scatter](04_flow_scatter.png)

## Data dictionary

See [data_dictionary.md](data_dictionary.md).
