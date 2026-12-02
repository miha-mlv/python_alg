import sys, csv
from  TicketClass import Ticket

def main():
    ticket = Ticket(101, "VPN")
    print(ticket.describe())
    ticket.close()
    print(ticket.describe())
    print(ticket._name)

    






if __name__=="__main__":
    main()