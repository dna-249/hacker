import nmap
import paramiko
from dns import resolver

dn = resolver.resolve("annurhomes.com","A")
ip = []
for s in dn:
    ip.append(s)
ip = ip[0]
print(ip)
nm = nmap.PortScanner()
nm.scan(str(ip), arguments='-sV')
print(nm)
# all = nm.all_hosts() 
# print(all)
# print('all')