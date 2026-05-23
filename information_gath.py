import whois
import requests
import dns.resolver
import shodan
import argparse
import socket

argparse = argparse.ArgumentParser(description="this is the tool for information gathering")
argparse.add_argument("-d","--domain",help="Enter the domain ")
argparse.add_argument("-s","--shodan",help="enter shodan argument")
argparse.add_argument("-o","--output",help="output to the file")

args = argparse.parse_args()
domain = args.domain
ip = args.shodan
output = args.output

print("[+] getting whois info")
whois_result = ''

py = whois.query(domain)
try:

    whois_result += "name {}".format(py.name) + '\n'
except:
    pass
try:

    whois_result +="Registrar {}".format(py.registrar) + '\n'
except:
    pass
try:
    whois_result +="registrant {}".format(py.registrant) + '\n'
except:
    pass
try:
    whois_result +="creation date {}".format(py.creation_date) + '\n'
except:
    pass
try:
    whois_result +="expiration date {}".format(py.expiration_date) + '\n'
except:
    pass
try:
    whois_result +="registrant country {}".format(py.registrant_country) + '\n'
except:
    pass

print(whois_result)

#getting dns is info
dns_result = '' 

print("[+] getting dns info ")
try:

    for  a in dns.resolver.resolve(domain , 'A'):
        dns_result += "[+] A record {}".format(a.to_text()) + '\n'
except:
    pass
try:

    for  mx in dns.resolver.resolve(domain , 'MX'):
        dns_result += "[+] A record {}".format(mx.to_text()) + '\n'
except:
    pass
try:

    for  ns in dns.resolver.resolve(domain , 'NS'):
        dns_result += "[+] A record {}".format(ns.to_text()) + '\n'
except:
    pass
print(dns_result)



print("[+] getting geolocation info ")
geo_location = ''

response = requests.request('GET',"https://geolocation-db.com/json/" + socket.gethostbyname(domain)).json()
geo_location +=("[+] country code: {}".format(response['country_code'])) + '\n'
geo_location +=("[+] country name: {}".format(response['country_name'])) + '\n'
geo_location +=("[+] latitude {}: ".format(response['latitude'])) + '\n'
geo_location +=("[+] longitude {}: ".format(response['longitude'])) + '\n'
geo_location +=("[+] state {}".format(response['state'])) + '\n'
print(geo_location)

if (output):
    with open(output,'r') as file:

        file.write(whois_result)
        file.write(dns_result)
        file.write(geo_location)

