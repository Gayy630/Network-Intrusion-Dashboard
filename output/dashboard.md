# Network Intrusion Flow Dashboard

Offline descriptive analysis of labeled CIC-IDS2017 flow CSVs. These summaries describe observed associations and do not establish causes.

## Class distribution

| Label | Flows | Percent |
| :--- | ---: | ---: |
| benign | 2271320 | 80.319% |
| dos hulk | 230124 | 8.138% |
| portscan | 158804 | 5.616% |
| ddos | 128025 | 4.527% |
| dos goldeneye | 10293 | 0.364% |
| ftp-patator | 7935 | 0.281% |
| ssh-patator | 5897 | 0.209% |
| dos slowloris | 5796 | 0.205% |
| dos slowhttptest | 5499 | 0.194% |
| bot | 1956 | 0.069% |
| web attack   brute force | 1507 | 0.053% |
| web attack   xss | 652 | 0.023% |
| infiltration | 36 | 0.001% |
| web attack   sql injection | 21 | 0.001% |
| heartbleed | 11 | 0.000% |

## Benign vs attack-labeled statistics

Statistics exclude records with an invalid required analysis feature. Standard deviation is population SD. Percentiles are NumPy percentiles.

### Benign

| Feature | N | Mean | Median | Std | Min | P25 | P75 | P95 | Max |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Destination Port | 2271320 | 9404.988443 | 80.000000 | 19743.504963 | 0.000000 | 53.000000 | 443.000000 | 56369.000000 | 65535.000000 |
| Flow Duration | 2271320 | 11229599.544728 | 31003.000000 | 30133294.352708 | -13.000000 | 174.000000 | 455400.250000 | 113373950.100000 | 119999998.000000 |
| Total Fwd Packets | 2271320 | 10.661317 | 2.000000 | 836.862573 | 1.000000 | 2.000000 | 4.000000 | 21.000000 | 219759.000000 |
| Total Backward Packets | 2271320 | 12.147759 | 2.000000 | 1113.424227 | 0.000000 | 1.000000 | 2.000000 | 19.000000 | 291922.000000 |
| Flow Bytes/s | 2271320 | 1779841.556274 | 5149.772552 | 28143716.642524 | -261000000.000000 | 127.822011 | 260869.565200 | 3000000.000000 | 2071000000.000000 |
| Flow Packets/s | 2271320 | 64778.594071 | 122.526496 | 239219.504504 | -2000000.000000 | 14.545597 | 21390.374330 | 565217.391300 | 4000000.000000 |
| Fwd Packet Length Mean | 2271320 | 66.442293 | 37.000000 | 204.324504 | 0.000000 | 6.000000 | 51.000000 | 153.853833 | 4672.000000 |
| Bwd Packet Length Mean | 2271320 | 160.920984 | 77.000000 | 283.654181 | 0.000000 | 2.000000 | 153.000000 | 724.827090 | 3787.339614 |
| SYN Flag Count | 2271320 | 0.054809 | 0.000000 | 0.227607 | 0.000000 | 0.000000 | 0.000000 | 1.000000 | 1.000000 |
| ACK Flag Count | 2271320 | 0.286533 | 0.000000 | 0.452142 | 0.000000 | 0.000000 | 1.000000 | 1.000000 | 1.000000 |
| Down/Up Ratio | 2271320 | 0.701174 | 1.000000 | 0.699369 | 0.000000 | 0.000000 | 1.000000 | 1.000000 | 156.000000 |
| Average Packet Size | 2271320 | 124.180572 | 74.250000 | 196.803681 | 0.000000 | 9.000000 | 124.500000 | 462.725375 | 3893.333333 |
| Active Mean | 2271320 | 76456.561322 | 0.000000 | 638595.962604 | 0.000000 | 0.000000 | 0.000000 | 244445.534090 | 110000000.000000 |
| Idle Mean | 2271320 | 3748898.041742 | 0.000000 | 13496167.049731 | 0.000000 | 0.000000 | 0.000000 | 10700000.000000 | 120000000.000000 |

### Attack-labeled

| Feature | N | Mean | Median | Std | Min | P25 | P75 | P95 | Max |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Destination Port | 556556 | 2578.858081 | 80.000000 | 8281.184347 | 0.000000 | 80.000000 | 902.000000 | 10012.000000 | 65389.000000 |
| Flow Duration | 556556 | 29374224.033008 | 347524.500000 | 42299870.324778 | 1.000000 | 49.000000 | 84229228.500000 | 99987684.750000 | 119995180.000000 |
| Total Fwd Packets | 556556 | 4.094876 | 3.000000 | 18.475160 | 1.000000 | 1.000000 | 6.000000 | 9.000000 | 5523.000000 |
| Total Backward Packets | 556556 | 3.287459 | 1.000000 | 16.610712 | 0.000000 | 1.000000 | 6.000000 | 7.000000 | 5525.000000 |
| Flow Bytes/s | 556556 | 315883.428083 | 144.370972 | 13594267.235547 | 0.000000 | 117.737608 | 113207.547200 | 320000.000000 | 1980000000.000000 |
| Flow Packets/s | 556556 | 95649.079143 | 24.825429 | 307529.587292 | 0.016718 | 0.163706 | 40816.326530 | 666666.666700 | 3000000.000000 |
| Fwd Packet Length Mean | 556556 | 24.848931 | 6.000000 | 65.914022 | 0.000000 | 0.000000 | 44.142857 | 97.714286 | 5940.857143 |
| Bwd Packet Length Mean | 556556 | 899.379642 | 6.000000 | 1047.097907 | 0.000000 | 0.000000 | 1932.500000 | 2321.400000 | 5800.500000 |
| SYN Flag Count | 556556 | 0.012062 | 0.000000 | 0.109161 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 1.000000 |
| ACK Flag Count | 556556 | 0.432772 | 0.000000 | 0.495460 | 0.000000 | 0.000000 | 1.000000 | 1.000000 | 1.000000 |
| Down/Up Ratio | 556556 | 0.613121 | 1.000000 | 0.592592 | 0.000000 | 0.000000 | 1.000000 | 2.000000 | 6.000000 |
| Average Packet Size | 556556 | 469.640378 | 7.500000 | 553.210314 | 0.000000 | 3.000000 | 920.615385 | 1454.125000 | 2324.200000 |
| Active Mean | 556556 | 102763.269526 | 0.000000 | 689064.396248 | 0.000000 | 0.000000 | 993.000000 | 13036.000000 | 34300000.000000 |
| Idle Mean | 556556 | 26997490.585033 | 0.000000 | 40770078.880822 | 0.000000 | 0.000000 | 82700000.000000 | 99400000.000000 | 120000000.000000 |

## Top attack categories comparison

| Feature | Category | N | Median | P95 |
| :--- | :--- | ---: | ---: | ---: |
| Destination Port | dos hulk | 230124 | 80 | 80 |
| Flow Duration | dos hulk | 230124 | 8.49443e+07 | 1.00608e+08 |
| Total Fwd Packets | dos hulk | 230124 | 6 | 9 |
| Total Backward Packets | dos hulk | 230124 | 6 | 7 |
| Flow Bytes/s | dos hulk | 230124 | 121.169 | 34481.6 |
| Flow Packets/s | dos hulk | 230124 | 0.162737 | 1e+06 |
| Fwd Packet Length Mean | dos hulk | 230124 | 46.375 | 118.333 |
| Bwd Packet Length Mean | dos hulk | 230124 | 1656.43 | 2319 |
| SYN Flag Count | dos hulk | 230124 | 0 | 0 |
| ACK Flag Count | dos hulk | 230124 | 1 | 1 |
| Down/Up Ratio | dos hulk | 230124 | 0 | 1 |
| Average Packet Size | dos hulk | 230124 | 853.643 | 1200.9 |
| Active Mean | dos hulk | 230124 | 10 | 13011 |
| Idle Mean | dos hulk | 230124 | 8.45e+07 | 1e+08 |
| Destination Port | portscan | 158804 | 3690 | 49156 |
| Flow Duration | portscan | 158804 | 47 | 90 |
| Total Fwd Packets | portscan | 158804 | 1 | 1 |
| Total Backward Packets | portscan | 158804 | 1 | 1 |
| Flow Bytes/s | portscan | 158804 | 139535 | 500000 |
| Flow Packets/s | portscan | 158804 | 42553.2 | 153846 |
| Fwd Packet Length Mean | portscan | 158804 | 0 | 2 |
| Bwd Packet Length Mean | portscan | 158804 | 6 | 6 |
| SYN Flag Count | portscan | 158804 | 0 | 0 |
| ACK Flag Count | portscan | 158804 | 0 | 0 |
| Down/Up Ratio | portscan | 158804 | 1 | 1 |
| Average Packet Size | portscan | 158804 | 3 | 5 |
| Active Mean | portscan | 158804 | 0 | 0 |
| Idle Mean | portscan | 158804 | 0 | 0 |

The table and plot compare observed distributions for dos hulk and portscan. Differences are descriptive and do not imply causal relationships.