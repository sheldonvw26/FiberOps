
# FIBREOPS VERIFY
# Version 0.1
# Fault information system

ticket_number = input("ticket/flow number: ").strip()
area = input("complex/estate/house and street number: ").strip().lower()
pop = input("Pop(RWIP): ").strip()
olt = input("OLT(OLT05): ").strip()
port = input("port number(5-2-1): ").strip()
before_rx = -40.0                                                  #will automaticaly be updated
repair_status = input("ETR with comment: ").strip().lower()

print("==========================================================================================")

print('====TICKET UPDATE====')

print(f'ticket number: {ticket_number} ')
print(f'Area: {area} ')
print(f'Pop and OLT port: {pop} - {olt} - {port}')
print(f'OPtical signal level: {optical_rxlevel}')
print(f'Repair status: {repair_status}')

